# Wearable Motion & Activity Data Logger (Motion Logger v1.0)
# مسجل البيانات الحركية والأنشطة البدنية القابل للارتداء

A standalone, battery-powered embedded wearable system built on the **Seeed Studio XIAO nRF52840 Sense** to capture 6-axis inertial motion data (3D Acceleration & Gyroscope) across physical activities (**Walk, Jog, Run**) and log timestamped datasets directly onto a **MicroSD Card** in `.csv` format for engineering analysis and Machine Learning applications.

نظام مدمج محمول ومستقل يعمل بالبطارية مبني على متحكم **Seeed Studio XIAO nRF52840 Sense** لجمع وتسجيل البيانات الحركية سداسية المحاور (التسارع الخطي والسرعة الزاوية في الفضاء ثلاثي الأبعاد) أثناء ممارسة الأنشطة البدنية (**المشي، الهرولة، الجري**)، وحفظها تلقائياً مع الطابع الزمني بصيغة `.csv` على بطاقة **MicroSD** لبناء قواعد بيانات جاهزة للتحليل الهندسي وتطبيقات التعلم الآلي (Machine Learning).

---

## Project Collaboration & Roles | فريق العمل وتوزيع الأدوار

- **Embedded Systems & Firmware Development (Awadh Turki):** Designed and programmed the complete CircuitPython firmware (`code.py`), 6-axis IMU sensor interfacing, single-button multi-state control logic, OLED UI, PWM audio feedback, and power-safe MicroSD CSV logging.
  **تطوير الأنظمة المدمجة والبرمجة (عوض تركي):** برمجة النظام بالكامل بلغة CircuitPython، ربط حساس الحركة سداسي المحاور، منطق التحكم متعدد الوظائف بزر واحد، واجهة شاشة OLED، التنبيهات الصوتية، وحفظ البيانات الآمن على بطاقة الذاكرة.
- **Data Analysis & Visualization (Teammate):** Processed the logged `.csv` motion datasets and performed comparative statistical analysis across Walk, Jog, and Run sessions.
  **تحليل البيانات والرسوم البيانية (عضو الفريق):** معالجة ملفات البيانات المسجلة واستخراج التحليلات والمقارنات البيانية لأنماط الحركة عبر الأنشطة المختلفة.

---

## Key Features | أبرز المميزات

- **6-Axis IMU Data Acquisition | قراءة البيانات الحركية سداسية المحاور:**
  Interfaces with the onboard **LSM6DS3TRC** sensor (`IMU_PWR`, `IMU_I2C`) to sample linear acceleration (`Accel_X, Y, Z`) and angular velocity (`Gyro_X, Y, Z`) at high frequency.
  يتصل بحساس الحركة المدمج **LSM6DS3TRC** لقياس التسارع الخطي والسرعة الزاوية في المحاور الثلاثة بدقة عالية.

- **Single-Button Multi-Function Control | التحكم متعدد الوظائف بزر واحد:**
  - **Short Press:** Cycle through activities (`Walk` → `Jog` → `Run`) with tactile audio click feedback.
  - **Long Press (`> 0.8s`):** Confirm activity selection and start the recording session.
  - **Hold During Recording (`> 1.5s`):** Safely abort the active session without corrupting logged CSV data.
  - **ضغطة قصيرة:** التنقل بين الأنشطة الثلاثة مع صوت نقرة تأكيدية.
  - **ضغطة مطولة (`> 0.8s`):** تأكيد النشاط المختار وبدء جلسة التسجيل.
  - **ضغطة مستمرة أثناء التسجيل (`> 1.5s`):** إلغاء الجلسة بأمان والعودة للقائمة الرئيسية دون إتلاف البيانات المحفوظة.

- **OLED Visual UI & Audio Feedback | واجهة شاشة OLED والتنبيه الصوتي:**
  Displays boot diagnostics, interactive activity menu, live recording timer (`MM:SS / 01:00`), and session completion/cancellation alerts on a **0.96" I2C OLED**, paired with multi-tone **PWM Buzzer** cues.
  يعرض شاشة الإقلاع، قائمة اختيار الأنشطة، مؤقت التسجيل المباشر، وتنبيهات الانتهاء أو الإلغاء على شاشة **OLED** مع نغمات صوتية مميزة عبر الـ **Buzzer**.

- **Power-Safe MicroSD CSV Logging | حفظ البيانات الآمن على بطاقة الذاكرة:**
  Automatically creates and appends structured CSV files (`Walk_data.csv`, `Jog_data.csv`, `Run_data.csv`) on FAT32 MicroSD storage, flushing every sample to prevent data loss upon early stop or power interruption.
  ينشئ ويحدّث ملفات CSV منظمة لكل نشاط تلقائياً على بطاقة الذاكرة، مع حفظ فوري لكل قراءة لضمان سلامة البيانات حتى عند إيقاف الجلسة مبكراً.

---

## Hardware Architecture | المكونات المادية والتوصيلات

| Component / المكون | Specification / المواصفات | Interface / المنفذ |
| :--- | :--- | :--- |
| **Microcontroller** | Seeed Studio XIAO nRF52840 Sense (ARM Cortex-M4) | Main Controller |
| **IMU Sensor** | Onboard 6-Axis LSM6DS3TRC (Accel + Gyro) | Internal I2C (`IMU_SDA`, `IMU_SCL`, `IMU_PWR`) |
| **Expansion Board** | Seeed Studio XIAO Expansion Board + LiPo Battery | Baseboard & Power Management |
| **OLED Display** | 0.96-inch Monochrome OLED (128x64) | I2C (`SDA`, `SCL`) |
| **Storage** | MicroSD Card (FAT32) | SPI (`SCK`, `MOSI`, `MISO`, `CS → D2`) |
| **User Input** | Tactile Push Button (Internal Pull-Up) | Digital Input (`D1`) |
| **Audio Feedback** | Piezo Buzzer | PWM Output (`A3`) |
| **Enclosure** | Custom 3D-Printed Wearable Case | Mechanical Housing |

---

## Repository Structure | هيكل الملفات

```text
wearable-motion-data-logger/
├── docs/
│   └── Activity_Analysis.xlsx    # Activity motion data analysis & charts | تحليل البيانات الحركية والرسوم البيانية
├── code.py                       # CircuitPython embedded firmware | الكود الرئيسي للمتحكم
└── README.md                     # Bilingual documentation | ملف التوثيق باللغتين
