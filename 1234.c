
#include <stdio.h>

#include <stdlib.h>

int main() {
    int *p;

    p = malloc(sizeof(int));

    *p = 10;

    printf("Value before free: %d\n", *p);

    free(p);

    p = NULL;

    printf("Memory freed safely.\n");

    return 0;
}