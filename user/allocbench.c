
#include "kernel/types.h"
#include "kernel/stat.h"
#include "user/user.h"
#include "kernel/fcntl.h"

#define FILE_COUNT 8
#define WRITE_COUNT 8
#define BLOCK_DATA 512

int
main(int argc, char *argv[])
{
  int fd, i, j;
  char name[16];
  char data[BLOCK_DATA];

  memset(data, 'A', sizeof(data));

  printf("ALLOC_BENCH_START\n");

  // Phase 1: Create eight files and write 4 KB to each.
  for (i = 0; i < FILE_COUNT; i++) {
    name[0] = 'f';
    name[1] = '0' + i;
    name[2] = 0;

    fd = open(name, O_CREATE | O_RDWR);
    if (fd < 0) {
      printf("ERROR: create failed: %s\n", name);
      exit(1);
    }

    for (j = 0; j < WRITE_COUNT; j++) {
      if (write(fd, data, sizeof(data)) != sizeof(data)) {
        printf("ERROR: write failed: %s\n", name);
        close(fd);
        exit(1);
      }
    }

    close(fd);
  }

  // Phase 2: Delete alternating files to create holes.
  for (i = 0; i < FILE_COUNT; i += 2) {
    name[0] = 'f';
    name[1] = '0' + i;
    name[2] = 0;

    if (unlink(name) < 0) {
      printf("ERROR: unlink failed: %s\n", name);
      exit(1);
    }
  }

  // Phase 3: Allocate four new files.
  for (i = 0; i < 4; i++) {
    name[0] = 'n';
    name[1] = '0' + i;
    name[2] = 0;

    fd = open(name, O_CREATE | O_RDWR);
    if (fd < 0) {
      printf("ERROR: create failed: %s\n", name);
      exit(1);
    }

    for (j = 0; j < WRITE_COUNT; j++) {
      if (write(fd, data, sizeof(data)) != sizeof(data)) {
        printf("ERROR: write failed: %s\n", name);
        close(fd);
        exit(1);
      }
    }

    close(fd);
  }

  printf("ALLOC_BENCH_DONE\n");
  exit(0);
}
