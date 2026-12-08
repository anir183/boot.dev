#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "checklist.h"

int main(int argc, char *argv[]) {
  if (argc >= 2 && strcmp(argv[1], "-h") == 0) {
    printf("launch - just ask Egon how it works\n");
    return EXIT_SUCCESS;
  }

  FILE *input = stdin;
  if (argc >= 2) {
    input = fopen(argv[1], "r");
    if (input == nullptr) {
      fprintf(stderr, "Could not open input\n");
      return EXIT_FAILURE;
    }
  }

  int count = 0;
  char buffer[256];
  while (fgets(buffer, sizeof(buffer), input) != nullptr) {
    size_t len = strlen(buffer);
    if (len > 0 && buffer[len - 1] == '\n') {
      buffer[len - 1] = '\0';
    }

    print_step(++count, buffer);
  }

  if (ferror(input)) {
    fprintf(stderr, "Could not read input\n");
    if (input != stdin) {
      fclose(input);
    }
    return EXIT_FAILURE;
  }

  if (input != stdin) {
    if (fclose(input) == EOF) {
      return EXIT_FAILURE;
    }
  }

  if (count == 0) {
    fprintf(stderr, "No launch steps\n");
    return EXIT_FAILURE;
  }

  if(argc >= 3) {
    FILE *report = fopen(argv[2], "w");
    if(report == nullptr) {
      fprintf(stderr, "Could not open report\n");
      return EXIT_FAILURE;
    }

    int write_result = fprintf(report, "%d steps ready for launch\n", count);
    int close_result = fclose(report);

    if(write_result < 0 || close_result == EOF) {
      fprintf(stderr, "Could not save report\n");
    }
  }

  return EXIT_SUCCESS;
}
