atlas_subdir( Combination )

atlas_depends_on_subdirs(PUBLIC
	CalibrationDataInterface
)

find_package( Boost COMPONENTS regex )
find_package( ROOT REQUIRED COMPONENTS Core Gpad Tree Hist RIO MathCore Graf Matrix RooFit RooFitCore)

atlas_add_library( Combination
     Combination/*.h
     Root/*.cxx
     PUBLIC_HEADERS Combination
     LINK_LIBRARIES ${Boost_LIBRARIES} ${ROOT_LIBRARIES} CalibrationDataInterfaceLib
     INCLUDE_DIRS ${Boost_INCLUDE_DIRS} ${ROOT_INCLUDE_DIRS} 
     )

file(GLOB files "util/*.cxx")
    foreach(file ${files})
    get_filename_component(exec_name ${file} NAME_WE)
    atlas_add_executable(${exec_name} ${file} 
                         LINK_LIBRARIES ${ROOT_LIBRARIES} Combination 
			 INCLUDE_DIRS ${ROOT_INCLUDE_DIRS} Combination)
endforeach()
