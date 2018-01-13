Segmentation format used used for part annotations

* The `elementType` specifies what the segmentation is over (`triangles` or `vertices`) and the `elementCount` specifies how many triangles/vertices there are. 

* Segmentation is given as array of numbers indicating the segment index corresponding to each triangle (i.e. it should be an array of `elementCount` with the `i`th element indicating the segment index for the `i`th triangle) 

* Multiple segmentations can be provided, each with a different name.  There doesn't have to be any relationship between the different segmentations.  Actual segmentations can be arbitrary.

* Labels for segments are provided as an array of strings (typically with 0 = 'unknown').


Example:
```
{
  "id": "xxx.yyy",                               
  "elementType": "triangles",
  "elementCount": 4837,
  "segmentation": [
    {
      "name": "faces",                   # Faces (in js/obj file), there are often quads
      "index": [ 0, 0, 1, 1, ...]
    },
    {
      "name": "materials",               # segmented by material
      "index": [ 0, 0, 0, 0, ...]
    },
    {
      "name": "meshes",                  # same as for material for original model (some models have multiple meshes)
      "index": [ 0, 0, 0, 0, ...]
    },
    {
      "name": "surfaces",                # result of normal based segmentation (respecting original mesh/material boundaries), mostly flattish, but can be curved
      "index": [ 0, 0, 0, 0, ...]
    },
    {
      "name": "pieces",                  # result of less aggressive (don't care about normal) segmentation (still respecting original mesh/material boundaries)      
      "index": [ 0, 0, 0, 0, ...]
    },
    {
      "name": "components",              # intended to be connected components (not the greatest), across different meshes/materials
      "index": [ 0, 0, 0, 0, ...]
    },
    {
      "name": "parts",                   # Annotated parts by some person!  
      "labels": [
        "unknown",
        "mattress",
        "bedcover",
        "pillow",
        "pillow",
        "bedframe"
      ],
      "index": [ 1, 1, 1, 1, ...]
    }
  ],
  "annId": 15044
}
```

# Improvements
Things that would be good to include: 
- change generic "id" to "modelId"? 
- format, version, suggested hierarchy 
- specify segmentation in terms of previously defined segmentations (for hierarchical segmentation)


Example (not real):
```
  {
    ...
    "format": ...
    "version": ...
    "hierarchies": [                                     # Array if we wanted multiple hierarchies
       {
          "name": ...
          "levels": ["faces", "surfaces", "parts"]
       }
    ],
    "segmentation": [
      {
        "name": "faces",
        "elementType": "triangles"
        "index": [ 0, 0, 1, 1, ...]                     # face index for each triangle
      },
      { 
        "name": "surfaces",
        "elementType": "faces",
        "index": [ 0, 0, 0, 0, 1, 1, 1, 1 ]             # surface index for each face           
      },
      {
        "name": "parts",
        "elementType": "surfaces",
        "index": [ 0, 1 ]                              # part index for each surfaces 
      }
    ]
  }
```

