cmake_minimum_required(VERSION 3.18)
project(AmberMods CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# OFF keeps the symbols (same code and addresses), to read crash backtraces.
option(ARKML_STRIP "Strip the built libraries" ON)

set(CORE ${CMAKE_CURRENT_SOURCE_DIR}/third_party/AmberCore)
if(NOT EXISTS ${CORE}/include/arkmod.h)
    message(FATAL_ERROR "AmberCore is missing, run: git submodule update --init")
endif()

# The loader's engine helpers and the code the mods share.
add_library(shared STATIC
    ${CORE}/src/elfsym.cpp
    ${CORE}/src/engine.cpp
    shared/i18n.cpp
    shared/shim.cpp
    shared/texture.cpp
    shared/umg.cpp)
target_include_directories(shared PUBLIC shared ${CORE}/include ${CORE}/src ${CORE}/third_party/angelscript/include)
target_compile_options(shared PUBLIC -fvisibility=hidden -O2 -Wall)
set_target_properties(shared PROPERTIES POSITION_INDEPENDENT_CODE ON)

function(add_mod name)
    file(GLOB sources CONFIGURE_DEPENDS mods/${name}/src/*.cpp)
    add_library(${name} SHARED ${sources})
    target_include_directories(${name} PRIVATE mods/${name}/src)
    target_link_libraries(${name} PRIVATE shared log dl)
    target_link_options(${name} PRIVATE -static-libstdc++ -Wl,--gc-sections $<$<BOOL:${ARKML_STRIP}>:-s>)
endfunction()

add_mod(arkml_i18n)
add_mod(arkml_modmenu)
add_mod(arkml_ui)
