#include <stddef.h>
#include <stdio.h>

static int sum(const int *values, size_t count) {
    int total = 0;
    for (size_t i = 0; i < count; ++i) total += values[i];
    return total;
}

int main(void) {
    const int values[] = {2, 4, 6};
    printf("sum=%d\n", sum(values, sizeof values / sizeof values[0]));
    return 0;
}
