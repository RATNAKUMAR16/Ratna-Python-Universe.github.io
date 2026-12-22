#include <errno.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    if (argc != 2) { fprintf(stderr, "usage: %s SCORE\n", argv[0]); return 2; }
    errno = 0; char *end = NULL; double score = strtod(argv[1], &end);
    if (errno != 0 || end == argv[1] || *end != '\0' || score < 0.0 || score > 100.0) {
        fprintf(stderr, "score must be a number from 0 to 100\n"); return 2;
    }
    puts(score >= 50.0 ? "pass" : "below-threshold");
    return 0;
}
