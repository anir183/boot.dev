#include <stdio.h>
#include <stdlib.h>

#include "checklist.h"

int main(void) {
  const char *steps[] = {"Fuel the rocket", "Board the crew",
                         "Start the countdown"};
  int count = 3;
  for (int i = 0; i < count; i++) {
    print_step(i + 1, steps[i]);
  }

  printf("Final step: %s\n", steps[count- 1]);

  return EXIT_SUCCESS;
}
