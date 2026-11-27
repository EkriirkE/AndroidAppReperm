run as root.  
Iterates the /data/system/packages.list file to get (and reset) the proper group permissions of each app folder in /data/data  
I made this for when copying app data backups manually from one phone to another to preserve application state.

When no parameter given, the entire packages.list is iterated.  Otherwise provide one app name per parameter.

Everything:  
`# python reperm.py`

Explicit app(s):  
`# python reperm.py  com.appname`
or
`# python reperm.py  com.appname  net.otherapp.name`

Also optionally pass `--restorecon` to fix SELinux issues on the reperm'd apps  
`# python reperm.py --restorecon`
