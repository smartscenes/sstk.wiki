# Batch rendering

Please see [`ssc`](../../blob/master/ssc) for overview of the SSC scripts.  

## Scripts
`render.js --id <id>` - Renders an asset using an asset id.

`render-file.js --input <filename>` - Renders an asset from file.

`scn2img.js --limit <n> --cameras <camfile> --id <sceneId>` - Renders a scene using viewpoints specified in a (gaps) camera file.

## Options

### Config file
Options can be specified in a config file using `--config_file <filename>`.
The config file can be used to specify how to load the asset as well as views to generate.  Common options to specify for asset loading is the `defaultUp` and `defaultFront` that specify how the asset should be oriented so the up/front aligns with the STK world up (Y) and front (-Z).

Examples of config files can be found in [`ssc/config`](../../blob/master/ssc/config) directory.  

Example of rendering with fully specified camera position in scene coordinate frame
[`ssc/config/render_model_normalized.json`](../../blob/master/ssc/config/render_model_normalized.json)
```
{
  "assetInfo": {
    "defaultUp": [ 0, 1, 0 ],             // Up vector for asset        
    "defaultFront": [ -1, 0, 0],          // Front vector for asset
    "defaultUnit": 1,                     // unit (in meters) at which asset was modeled
    "materialSidedness": "Front",
    "useVertexColors": true,
    "computeNormals": true
  },
  "view": {
    "coordinate_frame": "scene",          // Specify "scene" to use scene coordinate frame vs default world coordinate frame
    "position": [0, 0.5, -1],             // camera position
    "target": [0, 0, 0],                  // lookAt of camera
    "up": [0, 1, 0],                      // up axis for camera
    "near": 0.01,                         // near 
    "far": 100,                           // far
    "fov": 90                             // vertical field of view (horizontal field of view is computed based on aspect ratio)
  }
}
```

Example of rendering with automatically placed camera
[`ssc/config/render_scan.json`](../../blob/master/ssc/config/render_scan.json)
```
{
  "assetInfo": {
    "defaultUp": [ 0, 0, 1 ],            // Up vector for asset 
    "defaultFront": [ -1, 0, 0],         // Front vector for asset  
    "defaultUnit": 1,                    // unit (in meters) at which asset was modeled  
    "materialSidedness": "Front",
    "useVertexColors": true,
    "computeNormals": true
  },
  "view": {
    "phi": 0,                            // rotation from front (longitude in rad)
    "theta": 0.78539816339,              // angleFromHorizontal (latitude in rad)
    "distanceScale": 1.5                 // how far to be (multiplier of max bounding box dimension)
  }
}
```

### Shared options for rendering scripts
```
    # Rendering options
    --use_ambient_occlusion [flag]  Use ambient occlusion or not

    # Image options
    --width <width>                 Image width [default: 1000]
    --height <height>               Image height [default: 1000]
    --compress_png [flag]           Compress PNG output using pngquant
    --flipxy <fliptype>             Flip xy when generating image (default flip about 'upper_left' corner, use 'lower_left' to flip about lower left corner) 

    # Coloring and semantic segmentation options 
    --color_by <color_by>           Recoloring scheme 
    --color <color>                 Color when coloring by color
    --encode_index [flag]           Encode color index directly
    --write_index [flag]            Output index to file
    --index <filename>              Input index to use for consistent encoding
    --object_index <filename>       Input index to use for object ids
    --restrict_to_color_index [flag]  Restrict coloring to index  
```

### Rendering and view options for `render.js` and `render-file.js`
```
    # Render canonical views (left/right/bottom/top/front/back)
    --render_all_views [flag]       Render all canonical views

    # Turn table options
    --render_turntable [flag]       Render a sequence of turntable images and a video
    --turntable_step <degrees>      Degrees to step for each turntable step [default: 1]
    --framerate <frames per secs>   Frames per second for turntable video [default: 25]
    --tilt <tilt>                   Default tilt (from horizontal) in degrees [default: 60]
    --skip_video [flag]             If true, skips generation of turntable video

   # View parameters
   --view_index <view_index>        Which view to render [0-7 corresponding to default/left/right/bottom/top/front/back]
```

### Additional render options for `render.js`
```
    --use_lights [flag]             Whether to use lights
    --use_shadows [flag]            Whether to use shadows
```
Note that for light and shadow effects, your asset (scene or model) must have lights specified.  Otherwise, the scene will be dark and gloomy.  There is an known [issue](https://github.com/mrdoob/three.js/issues/11035) with using THREE.js for rendering shadows in that it will use too many uniforms (possibly exceeding what is supported by the GPU) and causing nothing to be rendered.  

### Generating turntable views
Use `--render_turntable` to generate turntable views of the asset.  A separate `png` is output for each view, and an `mp4` video is created using [`ffmpeg`](https://www.ffmpeg.org/).  Specify `--skip_video true` to not output the `mp4` video (if you don't have `ffmpeg` installed).  Use `--turntable_step <degrees>`, `--framerate <frames per secs>` to control the speed of the rotation and `--tilt <degrees>` to control the angle from horizontal.

### Specifying view

#### `view_index`
Use `--view_index <number>` to specify one of the canonical views.
```
left = 1
right = 2
bottom = 3
top = 4
front = 5
back = 6 
```

#### Custom view
To specify a custom view, create an config file and specify details of the view parameter in the config file
```
  ...
  "view": {
    "coordinate_frame": "scene",          // Specify "scene" to use scene coordinate frame vs default world coordinate frame
    "position": [0, 0.5, -1],             // camera position
    "target": [0, 0, 0],                  // lookAt of camera
    "up": [0, 1, 0],                      // up axis for camera
    "near": 0.01,                         // near 
    "far": 100,                           // far
    "fov": 90                             // vertical field of view (horizontal field of view is computed based on aspect ratio)
  }
```

#### Automatic camera positioning
For generating screen shots, it's convenient to have automatically computed camera views based on bounding box of the scene.  
```
  ...
  "view": {
    "cameraPositionStrategy": "positionByDistance",  // How to position the camera
    "phi": 0,                                   // rotation from front (longitude in rad)
    "theta": 0.78539816339,                     // angleFromHorizontal (latitude in rad)
    "distanceScale": 1.5                        // how far to be (multiplier of max bounding box dimension)
  }
```

How the camera is positioned is controlled by the `cameraPositionStrategy` 
```
  positionToFit (default) - position camera so object will fit in image (for screenshots)
  positionByDistance - position camera by distance away from axis aligned bounding box
  positionByCentroid - position camera by distance away from centroid
  positionToFixedResolution - position camera to give a fixed resolution
```

#### Camera parameters
Camera type and parameters can be specified using a config file.
```
  ...
  "camera": {
    "type": "perspective",          // Specify "orthographic" for orthographic camera
                                    // Should specify "left", "right", "top", "bottom" for orthographic camera
    "near": 0.01,                   // near 
    "far": 100,                     // far
    "fov": 90                       // vertical field of view (horizontal field of view is computed based on aspect ratio)
  }
```

### Semantic segmentation and coloring

Use `--color_by` to color the model/scene in exciting new ways.  By default, the colors used will be colors selected for human interpretation of the scene.  To generate semantic segmentation images for training, use the `--encode_index` option along with the `--write_index <filename>` to export the mapping from an encoded RGB png to the labels.  Existing mappings can be imported using the `--index` option. 

The index of the object instance is encoded as a integer in the RGB (with R as highest bits and B as the lowest) channels in the image (the image itself is RGBA).   The index starts from 0 (for unknown) and goes up (the R will never be reached).  When encoding object parts, the part index is encoded in the R channel.  
If the pixel is outside of the scene, it has a alpha value of 0, otherwise the alpha is 255.

```
objectId - Color object by unique instance id
objectMaterialId - Color object parts by unique instance id and material 
objectPartId  - Color object parts by unique instance id and part id
objectPartLabel - Color object parts by part label
modelId - Color object by model id
material - Color object by material
category - Color object by material
roomType - Color objects by room type
depth
normal
wireframe
color - Color everything a single color
```

If using `--color_by color`, you must specify the color to use with `--color <color>`

## Examples
```
   # Rendering using the asset id and color by category
   ./render.js --id <id> --color_by category

   # Rendering using the asset id and color by single color
   ./render.js --id <id> --color_by color  --color '#fef9ed'

   # Rendering from a file with specified config file
   ./render-file.js --input <filename> --config_file <config_filename>
```
