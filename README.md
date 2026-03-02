# micro4

## DEVelopment ENVironment

### Linux Compiler

* Ubuntu 24.04.4 LTS (Noble Numbat)
* Kernal: Linux 6.17.0-14-generic
* Architecture: x86-64

#### ESP IDF
* $ apt install git wget flex bison gperf python3 python3-pip python3-venv cmake ninja-build ccache libffi-dev libssl-dev dfu-util libusb-1.0-0
* ~/esp$ git clone -b v5.5.1 --recursive https://github.com/espressif/esp-idf.git
* ~/esp/esp-idf$ ./install.sh esp32,esp32s3,esp32c6,esp32p4
* $ usermod -aG dialout $USER
* source esptoolenv/bin/activate
  
#### MicroPython
* $ apt install build-essential libffi-dev git pkg-config
* git clone https://github.com/nubcore/micropython.git
* git remote add upstream https://github.com/micropython/micropython
* make BOARD=ESP32_GENERIC_S3 BOARD_VARIANT=SPIRAM_OCT [deploy]
* pip install --user mpremote

#### LuLz
* apt install tmux htop curl mpv lolcat toilet
  
