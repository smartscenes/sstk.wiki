# Headless rendering using ssc scripts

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

#### Issue with using nVidia GPUs on Ubuntu

There is a known issue with support of headless-gl on nVidia GPU on Ubuntu: https://github.com/stackgl/headless-gl/issues/65 

You have likely encountered this if you see the following error:
```
node: symbol lookup error: ssc/node_modules/gl/build/Release/webgl.node: undefined symbol: _Z15XextFindDisplayP15_XExtensionInfoP9_XDisplay
```

To resolve this, try following the steps described in this comment: https://github.com/stackgl/headless-gl/issues/65#issuecomment-252742795 . It requires building the headless-gl library manually, and then copying the output `webgl.node` into the `ssc/node_modules/gl/build/Release/webgl.node` (overriding the version installed by default).

Be sure to save your built `webgl.node` somewhere safe.  If you ever do `npm install` in the `ssc` directory you will need to find your manually built `webgl.node` and copy it again. 
