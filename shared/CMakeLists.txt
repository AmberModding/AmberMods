# The loader's engine helpers and the code the mods share.
get_filename_component(CORE ../third_party/AmberCore ABSOLUTE)
if(NOT EXISTS ${CORE}/include/arkmod.h)
    message(FATAL_ERROR "AmberCore is missing, run: git submodule update --init")
endif()

add_library(shared STATIC
    ${CORE}/src/elfsym.cpp
    ${CORE}/src/engine.cpp
    i18n.cpp
    shim.cpp
    texture.cpp
    umg.cpp)
target_include_directories(shared PUBLIC . ${CORE}/include ${CORE}/src ${CORE}/third_party/angelscript/include)
target_compile_options(shared PUBLIC -fvisibility=hidden -O2 -Wall)
set_target_properties(shared PROPERTIES POSITION_INDEPENDENT_CODE ON)
