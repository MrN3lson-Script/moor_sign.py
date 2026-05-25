moor_sign.py – Recovered Utility for Intel Moorefield

⚠️ Status

This script is not the original – it was reconstructed through analysis and reverse engineering. The original moor_sign.py is considered lost and cannot be found in the public domain.

Nevertheless:

· The script's logic is reproduced exactly as in the original
· The code is completely rewritten for Python 3.11
· The script works correctly and has been successfully tested

The script will be updated over time (fixes, compatibility improvements).
Reconstruction author: MrN3lson

📌 Purpose

This script creates POS_sign.bin and dnx_fwr.bin files for use with Intel xFSTK when flashing older Intel Atom-based devices.

🧩 Compatibility

· ✅ For older ASUS / Intel devices only
· ✅ Intel Atom processor
· ⚠️ Tested on ASUS ZenFone 2 ZE551ML. Functionality on other models is not guaranteed (but may work).

📦 How to obtain source files

All required files for processing are located inside the original firmware in .raw format:

1. Take the original firmware .raw for your device
2. Extract the .raw as a ZIP archive (in most cases it's just a renamed ZIP)
3. Extract the contents – the required files for processing will be there

💡 Files inside the .raw have specific signatures ($DnX, $OSR, POSI, ANDROID!, IFWI!!!!, UMIP, etc.). The script will find what it needs automatically.

🚀 Usage

python3 moor_sign.py <input_file> <output_file>

=================================================

moor_sign.py – Восстановленная утилита для Intel Moorefield

⚠️ Статус

Этот скрипт не является оригинальным — он был воссоздан на основе анализа и обратной разработки. Исходный moor_sign.py считается утерянным и не найден в открытом доступе.

Тем не менее:
· Логика скрипта воспроизведена в точности, как в оригинале.
· Код полностью переписан для Python 3.11.
· Скрипт работает корректно и успешно протестирован.

Скрипт будет обновляться со временем (исправления, улучшения совместимости).
Автор восстановления: MrN3lson

📌 Назначение

Этот скрипт создаёт файлы POS_sign.bin и dnx_fwr.bin для использования с Intel xFSTK при прошивке старых устройств на базе Intel Atom.

🧩 Совместимость

· ✅ Только для старых устройств ASUS / Intel.
· ✅ Процессор Intel Atom.
· ⚠️ Протестировано на ASUS ZenFone 2 ZE551ML. Работоспособность на других моделях не гарантируется (но может работать).

📦 Как получить исходные файлы

Все необходимые для обработки файлы находятся внутри оригинальной прошивки в формате .raw:

1. Возьмите оригинальную прошивку .raw для вашего устройства.
2. Распакуйте .raw как ZIP-архив (в большинстве случаев это просто переименованный ZIP).
3. Извлеките содержимое — внутри будут нужные для обработки файлы.

💡 Примечание: файлы внутри .raw имеют определённые сигнатуры ($DnX, $OSR, POSI, ANDROID!, IFWI!!!!, UMIP и т.д.). Скрипт найдёт всё необходимое автоматически.

🚀 Использование

python3 moor_sign.py <входной_файл> <выходной_файл>
