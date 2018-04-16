## Troubleshooting Web-based STK applications

### Chrome

#### Annotator/viewer is very slow or doesn't work
The STK uses WebGL and your GPU.  You need to make sure that your browser (chrome) is using it!
1. Checking the status of GPU acceleration in chrome by going to the address chrome://gpu in chrome -- all the GPU feature fields should say "hardware accelerated".
2. If some fields above state "software only" or "disabled", following this troubleshooting guide to enable GPU acceleration: https://superuser.com/questions/836832/how-can-i-enable-webgl-in-my-browser 
   Example: go to chrome://flags and set "Override software rendering list" to enabled,

#### Other errors - something is going wrong with the web based annotator/viewer, but I don't know what!
To debug what is going wrong in Chrome, you should use the developer tools:
1. Click on the 3 dots on the upper right end of the chrome tool bar and select "More Tools" ->  "Developer Tools"
    (see https://developer.chrome.com/devtools)
    Panel should open on the bottom of your chrome window.
2. Click on the 'Console' tab on the dev tools panel.
    (see https://developers.google.com/web/tools/chrome-devtools/console)
3. Please right click on the panel and click "Save as..." to save a log (see bottom of above link) that you can send to the STK team.
   
## Troubleshooting command-line STK scripts

### Rendering using ssc

We use https://github.com/stackgl/headless-gl/ for offscreen/headless rendering.  There are some known issues/difficulties with this.

#### Remote headless rendering
If you are trying to use a remote machine for rendering, you will need to make sure you can get a WebGL context.
There are several options for achieving this.

##### Using xvfb-run
It is possible to run the code on machines without a full X server session using the `xvfb-run` tool. See https://github.com/stackgl/headless-gl#how-can-headless-gl-be-used-on-a-headless-linux-machine for details. You can prefix command calls to the simulator with `xvfb-run` in this way: e.g., `NODE_BASE_URL=http://localhost:8010 xvfb-run -s "-ac -screen 0 1280x1024x24" render-file.js --input <filename>`. If you still have issues, check that the `LIBGL_ALWAYS_INDIRECT` environment variable is not defined. If it is defined, you can use `unset LIBGL_ALWAYS_INDIRECT` to undefine it.  In case you encounter problems, please run `xvfb-run -s "-ac -screen 0 1280x1024x24" xvinfo` and/or `xvfb-run -s "-ac -screen 0 1280x1024x24" glxinfo` and follow up by reporting these outputs and your overall machine configuration.

##### VirtualGL and VNC
If you have x11 and a desktop manager setup (or are willing to do so), you can setup VirtualGL and VNC to for remote rendering.
See basic steps: https://gist.github.com/cyberang3l/422a77a47bdc15a0824d5cca47e64ba2
See detailed instructions: https://virtualgl.org/vgldoc/2_1_1/

#### Issue with creating WebGL context
If you get the following error:
```
THREE.WebGLRenderer 73
THREE.WebGLRenderer: Error creating WebGL context.
...
TypeError: Cannot read property 'getExtension' of null
```
you were not able to get a WebGL context.  To fix this, please setup your machine to support remote headless rendering using `xvfb-run` or VirtualGL + VNC.

#### Issue with `npm install` in `ssc` directory (when compiling `libANGLE`)
When trying to do `npm install` in the `ssc` directory, you encounter the following message:
```
../angle/src/libANGLE/renderer/gl/glx/FunctionsGLX.cpp:15:20: fatal error: GL/glx.h: No such file or directory
 #include <GL/glx.h>
```

This means that you are missing the opengl headers.  
To install them on Ubuntu:
```
sudo apt-get install build-essential libxi-dev libglu1-mesa-dev libglew-dev
```

#### Issue with missing `../build/Release/sharp.node` when running ssc script
The ssc uses the [sharp](http://sharp.dimens.io/en/stable/) image processing library.  It needs to compile itself and create a `node_modules/sharp/build/Release/sharp.node`.  Sometimes, for some reason, it fails to do.

Before you build `sharp.node` you should make sure you have `node-gyp` installed
```
npm install -g node-gyp
```

To build `sharp.node` (from the scene-toolkit directory)
```
cd ssc/node_models/sharp
node-gyp rebuild
```

If you have trouble building `sharp` due to missing `libvips` (a fast image processing library), you can install `libvips` as follows on Ubuntu (see [sharp installation](http://sharp.dimens.io/en/stable/install/) for more details):
```
sudo apt-get install libvips
```

#### Issue with using nVidia GPUs on Ubuntu

There is a known issue with support of headless-gl on nVidia GPU on Ubuntu: https://github.com/stackgl/headless-gl/issues/65 

You have likely encountered this if you see the following error:
```
node: symbol lookup error: ssc/node_modules/gl/build/Release/webgl.node: undefined symbol: _Z15XextFindDisplayP15_XExtensionInfoP9_XDisplay
```

To resolve this, try following the steps described in this comment: https://github.com/stackgl/headless-gl/issues/65#issuecomment-252742795 . It requires building the headless-gl library manually, and then copying the output `webgl.node` into the `ssc/node_modules/gl/build/Release/webgl.node` (overriding the version installed by default).

Be sure to save your built `webgl.node` somewhere safe.  If you ever do `npm install` in the `ssc` directory you will need to find your manually built `webgl.node` and copy it again. 


#### Got out of memory ####

If your node program crashes with message `JavaScript heap out of memory`, you can give your node js process more memory by running it with the `--max-oldspace-size` option:
```
node --max-old-space-size=2048
```
By default v8 has a memory limit of 512mb on 32-bit systems, and 1gb on 64-bit systems.

#### Problem with using Node v9.x.x ####
We have not yet tried running with the most recent version of Node.  Please let us know what issues you experience!