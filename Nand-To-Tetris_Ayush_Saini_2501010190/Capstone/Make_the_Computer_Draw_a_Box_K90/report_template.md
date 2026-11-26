# Capstone Report: Make the Computer Draw a Box

**Name:** [Your name]  
**Roll number:** [Your roll number]  
**Personal number K:** 90

## 1. Aim
The aim of this project is to build the Hack computer using HDL, write a Python assembler, and create a Hack assembly program that displays a black rectangle while a keyboard key is pressed.

## 2. Box calculation
- Starting row = K = 90
- Height = 20 rows
- Width = 16 × ((K mod 4) + 1) = 16 × 3 = 48 pixels
- Words per row = 48 / 16 = 3
- Starting address = SCREEN + 32 × 90 = 16384 + 2880 = 19264
- Total words to draw/clear = 20 × 3 = 60

## 3. Part A: Hardware construction
I connected the CPU, Memory and Computer HDL chips. The CPU contains the ALU, A register, D register and program counter. Memory connects RAM, Screen and Keyboard.

**Insert screenshots of:** CPU.tst, Memory.tst, ComputerAdd.tst, ComputerMax.tst and ComputerRect.tst results.

## 4. Part B: Python assembler
The assembler uses two passes. In the first pass it removes comments/blank lines and records labels with ROM addresses. In the second pass it converts A-instructions and C-instructions into 16-bit binary instructions. New variables are assigned RAM addresses starting at 16.

Since K mod 3 = 0, the additional feature is implemented: the assembler writes label and variable addresses to `symbols.txt`.

**Insert screenshots of:** assembler run and a small section of Box.hack/symbols.txt.

## 5. Part C: Box program
The program checks the keyboard memory address. If a key is pressed, it writes -1 to 60 consecutive screen words beginning at address 19264. This creates a 48-pixel-wide and 20-row-high black rectangle. If no key is pressed, it writes 0 to those same words, clearing the rectangle.

**Insert screenshot of:** the rectangle in the CPU Emulator.

## 6. Mistake fixed
One mistake I corrected was [describe your actual mistake]. I checked the screen address calculation and confirmed that one screen row contains 32 words. Therefore, the first word of row 90 is at SCREEN + 32 × 90 = 19264. This helped me draw the rectangle at the correct position.

## 7. Conclusion
This project helped me understand how HDL components work together, how assembly instructions are translated into machine code, and how memory-mapped screen and keyboard devices are controlled by a Hack program.
