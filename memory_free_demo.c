#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *p = malloc(sizeof(int));

    if (p == NULL) {
        printf("Memory allocation failed.\n");
        return 1;
    }

    *p = 100;

    printf("Before free:\n");
    printf("p address = %p\n", (void *)p);
    printf("p value   = %d\n\n", *p);

    free(p);

    printf("After free(p):\n");
    printf("p still stores old address = %p\n", (void *)p);
    printf("But this address is NOT safe to use now.\n");
    printf("This is called a dangling pointer.\n\n");
    

    p = NULL;

    printf("After p = NULL:\n");
    printf("p address = %p\n", (void *)p);
    printf("Now free(p) is safe because free(NULL) does nothing.\n\n");

    free(p);

    int *a = malloc(sizeof(int));
    int *b = a;

    if (a == NULL) {
        printf("Second memory allocation failed.\n");
        return 1;
    }

    *a = 500;

    printf("Pointer alias example:\n");
    printf("a and b point to same memory.\n");
    printf("a = %p, b = %p\n", (void *)a, (void *)b);

    free(a);
    a = NULL;

    printf("\nAfter free(a) and a = NULL:\n");
    printf("a = %p\n", (void *)a);
    printf("b = %p\n", (void *)b);
    printf("b is still dangling because it points to freed memory.\n");
    printf("So never use *b or free(b) here.\n");

    b = NULL;

    return 0;
}
