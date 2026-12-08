#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "checklist.h"

int main(void) {
  int count = 0;
  char buffer[256];

  while (fgets(buffer, sizeof(buffer), stdin) != nullptr) {
    size_t len = strlen(buffer);
    if (len > 0 && buffer[len - 1] == '\n') {
      buffer[len - 1] = '\0';
    }

    print_step(++count, buffer);
  }

  if (ferror(stdin)) {
    fprintf(stderr, "Failed to read input\n");
    return EXIT_FAILURE;
  }

  return EXIT_SUCCESS;
}
