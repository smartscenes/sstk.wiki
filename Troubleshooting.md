## Web-based STK applications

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

# SSC scripts

#### Got out of memory ####

If your node program crashes with message `JavaScript heap out of memory`, you can give your node js process more memory by running it with the `--max-oldspace-size` option:
```
node --max-old-space-size=2048
```
By default v8 has a memory limit of 512mb on 32-bit systems, and 1gb on 64-bit systems.

#### Problem with using Node v9.x.x ####
We have not yet tried running with the most recent version of Node.  Please let us know what issues you experience!