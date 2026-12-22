# add_mod(name): builds the mod in the current folder from its src and the shared code.

# OFF keeps the symbols (same code and addresses), to read crash backtraces.
option(ARKML_STRIP "Strip the built libraries" ON)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if(NOT TARGET shared)
    add_subdirectory(${CMAKE_CURRENT_LIST_DIR} ${CMAKE_BINARY_DIR}/shared)
endif()

function(add_mod name)
    file(GLOB sources CONFIGURE_DEPENDS src/*.cpp)
    add_library(${name} SHARED ${sources})
    target_include_directories(${name} PRIVATE src)
    target_link_libraries(${name} PRIVATE shared log dl)
    target_link_options(${name} PRIVATE -static-libstdc++ -Wl,--gc-sections $<$<BOOL:${ARKML_STRIP}>:-s>)
endfunction()
