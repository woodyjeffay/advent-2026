#include <stdio.h>
#include <stdlib.h>

#define MAX_NUMBERS 4096

// For qsort: puts bigger numbers first
static int compare_desc(const void *a, const void *b) {
    int x = *(const int *)a;
    int y = *(const int *)b;
    return (y > x) - (y < x);
}

int main(void) {
    // Open a file in read mode
    FILE *fptr = fopen("data.txt", "r");
    if (fptr == NULL) {
        perror("data.txt");
        return 1;
    }

    char myString[100];          // holds one line at a time
    int numbers[MAX_NUMBERS];    // every number from the file
    int count = 0;

    // fgets reads up to and including each '\n', so each pass is one line
    while (fgets(myString, sizeof myString, fptr)) {
        if (count == MAX_NUMBERS) {
            fprintf(stderr, "too many numbers (max %d)\n", MAX_NUMBERS);
            break;
        }
        numbers[count++] = (int)strtol(myString, NULL, 10);
    }

    fclose(fptr);

    // Sort largest to smallest
    qsort(numbers, count, sizeof numbers[0], compare_desc);

    // Print the top 3 (or fewer if the file is short)
    for (int i = 0; i < 20 && i < count; i++) {
        printf("%d\n", numbers[i]);
    }

    return 0;
}
