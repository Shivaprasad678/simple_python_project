.PHONY: all clean test run

BUILD_DIR := build
LIB := $(BUILD_DIR)/libvehicle.so
CXX ?= g++
CXXFLAGS := -std=c++17 -O2 -Wall -Wextra -Wpedantic -fPIC

all: $(LIB)

$(LIB): cpp/src/vehicle.cpp cpp/include/vehicle.h
	mkdir -p $(BUILD_DIR)
	$(CXX) $(CXXFLAGS) -shared -Icpp/include cpp/src/vehicle.cpp -o $(LIB)

test: $(LIB)
	python3 -m unittest discover -s python/tests -v
	cd cpp/tests && $(CXX) $(CXXFLAGS) -I../include ../src/vehicle.cpp vehicle_test.cpp -o vehicle_test && ./vehicle_test

run: $(LIB)
	PYTHONPATH=. python3 python/demo.py

clean:
	rm -rf $(BUILD_DIR) cpp/tests/vehicle_test
