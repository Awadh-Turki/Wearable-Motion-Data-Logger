import board
import busio
import digitalio
import time
import storage
import pwmio
import adafruit_ssd1306
import adafruit_sdcard
from adafruit_lsm6ds.lsm6ds3trc import LSM6DS3TRC

# --- 1. Setup Display, Button, and Buzzer ---
i2c = busio.I2C(board.SCL, board.SDA)
oled = adafruit_ssd1306.SSD1306_I2C(128, 64, i2c)

button = digitalio.DigitalInOut(board.D1)
button.direction = digitalio.Direction.INPUT
button.pull = digitalio.Pull.UP

try:
    buzzer = pwmio.PWMOut(board.A3, duty_cycle=0, frequency=1000, variable_frequency=True)
except:
    buzzer = None

def beep(freq, duration_beep):
    if buzzer:
        buzzer.frequency = freq
        buzzer.duty_cycle = 32768
        time.sleep(duration_beep)
        buzzer.duty_cycle = 0

# --- 2. Setup IMU Sensor ---
imu_pwr = digitalio.DigitalInOut(board.IMU_PWR)
imu_pwr.direction = digitalio.Direction.OUTPUT
imu_pwr.value = True
time.sleep(0.1)
imu_i2c = busio.I2C(board.IMU_SCL, board.IMU_SDA)
sensor = LSM6DS3TRC(imu_i2c)

# --- 3. Setup SD Card ---
try:
    spi = busio.SPI(board.SCK, board.MOSI, board.MISO)
    cs = digitalio.DigitalInOut(board.D2)
    sdcard = adafruit_sdcard.SDCard(spi, cs)
    vfs = storage.VfsFat(sdcard)
    storage.mount(vfs, "/sd")
    sd_ready = True
except Exception as e:
    sd_ready = False
    oled.fill(0)
    oled.text("SD Card Error!", 20, 25, 1)
    oled.show()
    while True:
        pass

# --- 4. Startup Screen ---
def show_startup_screen():
    oled.fill(0)
    oled.fill_rect(0, 0, 128, 16, 1)
    oled.text("SYSTEM BOOT", 30, 4, 0)
    
    oled.text("Motion Logger v1.0", 12, 25, 1)
    oled.text("Initializing...", 22, 45, 1)
    oled.show()
    
    beep(500, 0.1)
    time.sleep(0.05)
    beep(1000, 0.1)
    time.sleep(0.05)
    beep(2000, 0.15)
    
    time.sleep(2)

if sd_ready:
    show_startup_screen()

# --- 5. Activity Menu ---
activities = ["Walk", "Jog", "Run"]
selection = 0

def draw_menu(sel):
    oled.fill(0)
    oled.fill_rect(0, 0, 128, 16, 1)
    oled.text("ACTIVITY MENU", 26, 4, 0)
    
    act = activities[sel]
    x_pos = (128 - (len(act) * 6)) // 2
    oled.text("<", 15, 27, 1)
    oled.text(act, x_pos, 27, 1)
    oled.text(">", 108, 27, 1)
    
    oled.hline(0, 45, 128, 1)
    oled.text("Hold to Select", 22, 52, 1)
    oled.show()

# --- Main Program Loop ---
while sd_ready:
    # --- Menu Selection ---
    while True:
        draw_menu(selection)
        
        if not button.value:
            press_start = time.monotonic()
            while not button.value:
                if time.monotonic() - press_start > 0.8:
                    break
                time.sleep(0.05)
                
            press_duration = time.monotonic() - press_start
            
            if press_duration > 0.8:
                beep(1500, 0.4)
                while not button.value:
                    time.sleep(0.05)
                break 
            else:
                selection += 1
                if selection > 2:
                    selection = 0
                beep(800, 0.05)
                draw_menu(selection)
                while not button.value:
                    time.sleep(0.05)
                    
        time.sleep(0.05)

    # --- Start Data Recording ---
    activity_name = activities[selection]
    filename = f"/sd/{activity_name}_data.csv"

    with open(filename, "a") as f:
        f.write("Time_s,Accel_X,Accel_Y,Accel_Z,Gyro_X,Gyro_Y,Gyro_Z\n")

    start_time = time.monotonic()
    duration = 60  # 60 seconds = 1 minute
    last_oled_update = 0

    button_press_start = 0
    is_cancelled = False

    while True:
        current_time = time.monotonic()
        elapsed = current_time - start_time
        
        if elapsed >= duration:
            break
            
        # --- Cancel Check Logic ---
        if not button.value:
            if button_press_start == 0:
                button_press_start = current_time
            elif current_time - button_press_start > 1.5:
                is_cancelled = True
                break
        else:
            button_press_start = 0
            
        ax, ay, az = sensor.acceleration
        gx, gy, gz = sensor.gyro
        
        with open(filename, "a") as f:
            f.write(f"{elapsed:.2f},{ax:.2f},{ay:.2f},{az:.2f},{gx:.2f},{gy:.2f},{gz:.2f}\n")
            
        if current_time - last_oled_update >= 1.0:
            oled.fill(0)
            oled.fill_rect(0, 0, 128, 16, 1)
            oled.text("RECORDING...", 29, 4, 0)
            
            oled.text(f"Mode: {activity_name}", 5, 25, 1)
            
            mins = int(elapsed) // 60
            secs = int(elapsed) % 60
            oled.text(f"Time: {mins:02d}:{secs:02d} / 01:00", 5, 45, 1)
            oled.show()
            last_oled_update = current_time
            
        time.sleep(0.05)

    # --- End or Cancel Message ---
    if is_cancelled:
        beep(500, 0.6)
        oled.fill(0)
        oled.fill_rect(0, 0, 128, 16, 1)
        oled.text("CANCELLED!", 35, 4, 0)
        oled.text("Recording Stopped", 12, 35, 1)
        oled.show()
        time.sleep(3) 
        
        while not button.value:
            time.sleep(0.05)
            
    else:
        beep(1000, 0.1)
        time.sleep(0.1)
        beep(1000, 0.1)
        time.sleep(0.1)
        beep(1500, 0.4)

        oled.fill(0)
        oled.fill_rect(0, 0, 128, 16, 1)
        oled.text("FINISHED", 40, 4, 0)
        oled.text("Data Saved to SD", 16, 35, 1)
        oled.show()
        time.sleep(4) 
        
        while not button.value:
            time.sleep(0.05)
