#include <stdio.h>
#include <string.h>

int main() {
    char buffer[16];

    printf("Enter input: ");
    gets(buffer);   // unsafe function

    printf("You entered: %s\n", buffer);

    return 0;
}

/*
1. Long input overflows buffer and may crash program
2. Dangerous because attacker can overwrite memory
3. Fix: use fgets() instead of gets()
*/ 

