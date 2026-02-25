## Hardware

### Pre-requisites

- 2+ UWB devices (anchors + tag) supported by this firmware
- Micro USB cables for each device (power + data)

## Software

### Pre-requisites

- CMake
- Python (3.11 recommended)
- ARM GCC toolchain (for cross-compilation)
- USB-to-UART driver for your platform (if required)

Follow the official documentation for each tool to install the above prerequisites.

### Setup

> [!TIP]
>
> This project has ready-to-use CMake Profiles and Flash Scripts for CLion IDE. If possible, use CLion for the best experience.

When the above software is installed, you can proceed with the following steps:

1. Clone the repository

    ```bash
    git clone git@github.com:submissioneaai2026/manuscript-supplementary.git
    ```

2. **Download and install the vendor SDK**

    > [!WARNING]
    >
    > The required SDK/tooling is proprietary and cannot be distributed with this repository. You must obtain it from the vendor.

    - Download the SDK version specified for this project (version identifier omitted for double-blind review)
    - Extract the SDK to the `sdk/` directory in the project root

3. Configure the SDK path in `config.env`

    Open the `config.env` file and set the `SDK_ROOT` variable to point to your SDK installation:

    ```bash
    SDK_ROOT=./sdk/SDK_1_4_8
    ```

4. Install the required Python packages

    ```bash
    pip install -r requirements.txt
    ```

5. Provide the path to your Python interpreter in the `config.env` file

    ```bash
    PYTHON_PATH={path_to_your_python_interpreter}
    ```

### Build

1. Create a build directory

    ```bash
    cmake -B cmake-build-release -DCMAKE_BUILD_TYPE=Release
    ```

2. Build the project

    ```bash
    cmake --build cmake-build-release
    ```

    > [!NOTE]  
    >
    > Make sure you have downloaded and configured the required vendor SDK as described in the Setup section. The SDK path must be set in `config.env` before building.

### Flash

1. Connect the device(s) to your computer using a micro USB cable

2. Run the flash script

    ```bash
    ./upload.sh
    ```

    > [!NOTE]  
    >
    > By default, the script will flash the firmware to all connected devices. If you want to flash to a specific device(s), provide the device serial number(s) in the `config.env` file:
    >
    > ```bash
    > SERIAL_PORT=/dev/ttyUSB0,/dev/ttyUSB1
    > ```

## Configuration and Usage

### Configuration

Prior to using the system, you need to configure the firmware. All user-configurable settings are located in the `user_config.h` file.

1. Set the number of anchors that will be used in the system

    ```c
    #define NUM_ANCHORS {number_of_anchors}
    ```

2. Set the addresses of the anchors

    To determine the address of an anchor, set `SETUP_MODE` to `1` and run the firmware. The address of the anchor will be displayed on the serial monitor (baud rate 115200).

    ```c
    uint16_t anchorAddresses[NUM_ANCHORS] = {0xFFFF, ...};
    ```

Other settings are optional and can be left as default.

### Usage

When the firmware is configured and flashed to the devices, you can use the system.

1. Ensure that all anchors are powered on
2. Connect the tag to a PC
3. By default, if the system is working correctly, the LEDs on the anchors and tag will simultaneously blink
4. The tag will send the logs to the PC via serial communication in encoded format for efficiency
5. To decode and record the logs, you will need to use the `reader` program located in the `reader` directory

> [!NOTE]  
>
> For the instructions on how to use the `reader` program, refer to the documentation in the `reader` directory
