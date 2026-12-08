CC = clang
CFLAGS = -std=c23 -Wall -Wextra -g -fsanitize=undefined -fno-sanitize-recover=all

launch: main.c checklist.c checklist.h
	$(CC) $(CFLAGS) -o launch main.c checklist.c
