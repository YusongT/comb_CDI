CXX = g++

CXXFLAGS=$(shell root-config --cflags)

LIBS=$(shell root-config --libs)
INCPATH=$(shell root-config --incdir)
LIBPATH=$(shell root-config --libdir)

EXESRC	=	$(wildcard continuous*.cpp)
EXE	=	$(basename $(EXESRC))

all	:	exe

exe	:	$(EXE)
	@echo "Executables built: "$(EXE)

%:	%.cpp
	@echo "Building executable : " $@
	@$(CXX) $(CXXFLAGS) -o $@ $< $(LIBS) -I$(INCPATH) -L$(LIBPATH)

clean	:
	@echo "cleaning executables"
	@rm -f $(EXE)