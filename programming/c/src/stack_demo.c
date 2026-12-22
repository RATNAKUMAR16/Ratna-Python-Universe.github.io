#include <stdbool.h>
#include <stddef.h>
#include <stdio.h>

#define CAPACITY 8
struct Stack { int items[CAPACITY]; size_t size; };
static bool push(struct Stack *stack, int value) {
    if (stack->size == CAPACITY) return false;
    stack->items[stack->size++] = value;
    return true;
}
static bool pop(struct Stack *stack, int *value) {
    if (stack->size == 0) return false;
    *value = stack->items[--stack->size];
    return true;
}
int main(void) {
    struct Stack stack = {{0}, 0}; int value = 0;
    if (!push(&stack, 5) || !pop(&stack, &value)) return 1;
    printf("popped=%d\n", value); return 0;
}
