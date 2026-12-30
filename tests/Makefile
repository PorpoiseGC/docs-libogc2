include $(DEVKITPRO)/libogc2/gamecube_rules

OBJECTS  := $(patsubst %.c,%.o,$(wildcard *.c))
DEPSDIR  := $(CURDIR)
CFLAGS   := -g -O2 -Wall $(MACHDEP) -I$(LIBOGC_INC)
LDFLAGS  := -g $(MACHDEP)
LIBPATHS := -L$(LIBOGC_LIB)
LIBS     := -logc -lm
LD       := $(CC)

.DEFAULT_GOAL := program.dol
program.elf: $(OBJECTS)
