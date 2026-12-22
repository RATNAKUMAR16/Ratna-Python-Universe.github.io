#include <stdio.h>

struct Reading { double value; int sequence; };

int main(void) {
    const struct Reading reading = {12.5, 1};
    FILE *file = fopen("reading.txt", "w");
    if (file == NULL) { perror("reading.txt"); return 1; }
    if (fprintf(file, "%d,%.2f\n", reading.sequence, reading.value) < 0) {
        perror("write"); fclose(file); return 1;
    }
    if (fclose(file) != 0) { perror("close"); return 1; }
    puts("Wrote one example record to reading.txt");
    return 0;
}
