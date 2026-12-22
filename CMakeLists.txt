# Builds all mods. Every folder in mods is also a project of its own.
cmake_minimum_required(VERSION 3.18)
project(AmberMods CXX)

set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR})
add_subdirectory(mods/arkml_i18n)
add_subdirectory(mods/arkml_modmenu)
add_subdirectory(mods/arkml_ui)
