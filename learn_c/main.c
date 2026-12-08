#include <stdio.h>
#include <stdlib.h>

int main(void) {
  const char *steps[] = {"Fuel the rocket", "Board the crew",
                         "Start the countdown"};
  int count = 3;
  for (int i = 0; i < count; i++) {
    printf("%d. %s\n", i + 1, steps[i]);
  }

  return EXIT_SUCCESS;
}
