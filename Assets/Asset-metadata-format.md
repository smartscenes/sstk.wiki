Assets need to be registered.

To register an asset group, you need to prepare a metadata json file with information about the asset group.

Next, you need to specify the list of asset ids.  This can be specified as a csv file or as a solr index url.

Example metadata json file (old)
```
{
  "source": "xxx",
  "assetType": "model",                       
  "rootPath": "${baseUrl}/data/xxx/",
  "defaultImageCount": 14,
  "screenShotPath": "${rootPath}/object_screenshots/${id}/${id}-${index}.png",
  "hasThumbnails": true,
  "originalScreenShotPath": "${rootPath}/objects/${baseVariantId}/${id}.png",
  "texturePath": "${rootPath}/texture/",
  "prefetchModelInfo": { "source": "xxx", "query": "*:*", "limit": 4000 },
  "voxels-solid": "${rootPath}/object_vox/object_vox_data/${baseVariantId}/${id}.binvox",
  "assetFields": ["parts"],
  "surfaces": {
    "file": "${rootPath}/object_segmentations/${id}/${id}-segments.json",
    "format": "indexedSegmentation"
  },
  "parts": {
    "file": "${rootPath}/object_part_annotations/${id}/${id}.json",
    "format": "indexedSegmentation"
  },
  "part-annotations": {
    "name": "parts",
    "format": "indexedSegmentation",
    "files": {
      "annIds": "${baseUrl}/part-annotations/list?itemId=${fullId}&$columns=id,workerId,data&format=json",
      "annotation": "${baseUrl}/query?qt=parts&annId=${annId}&modelId=${fullId}",
      "segmentation": "${rootPath}/object_segmentations/${id}/${id}-segments.json"
    }
  },
  "formats": [
    { 
      "name": "kmz",
      "format": "kmz",
      "path": "${rootPath}/objects/${baseVariantId}/${id}.kmz",
      "defaultUp": [ 0, 1, 0 ], "defaultFront": [ 0, 0, 1], "defaultUnit": 1,
      "voxelsAligned": true,
      "voxelsToModelTransform": [1, 0, 0, 0, 0, 1, 0, 1, 0]
    },
  ]
}
```

### Planned asset reorg 

Each asset will have a set of various data associated with it (different views of the given asset).

To accommodate the different types of data, the metadata format will be reorganized as described below.

For instance, a model can have associated with it the following types of data:
```
  mesh: 3D surface mesh representing the geometry and material of the model
  segment: A segmentation of the 3D mesh geometry into parts or regions
  voxel: Voxelization of the 3D mesh geometry into little voxels
  image: screenshots/renderings of the model
  video: recorded videos of the model
```

The data can be specified in one of the following ways:
1. A flat array with the `dataType` specified for each element
```
  "data": [{
    "name": "ply",
    "format": "ply",
    "dataType": "mesh",
    "path": ...
  },
  {
    "name": "surfaces",
    "dataType": "segment",
    "path": ... 
  }]
```
2. A object keyed by the type
This allows for data of the same type to be grouped together and for `defaultOptions` to be specified for each type.
If there are no `defaultOptions` for the type, the `data` field can be directly specified as an array.
```
  "dataTypes": {
    // Specifying default mesh options (used when loading the mesh)
    "mesh": {
       "defaultOptions": {
          ...
       },
       "data": [{
          "name": "ply",
          "format": "ply",
          "path": ...
       }]
    },
    // Specifying "data" array directly
    "segment": [{
       "name": "surfaces",
       "path": ...
    }]
  }
```