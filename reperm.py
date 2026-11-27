#!/usr/bin/env python
# --------========########========--------
# Reset Android app permissions in the /data/data foler
# 2025-03-06	Erik Johnson - EkriirkE
#
# Iterates the /data/system/packages.list file to get (and reset) the proper group permissions of each app folder & contents
# Run:
# 	python reperm.py
#
# Run only for app X X X...  (1 app per argument):
# 	python reperm.py com.whatsapp
#
# Also restore SELinux contexts:
# 	python reperm.py --restorecon
# --------========########========--------
import os
import sys

pkgs = [x.strip("/ ") for x in sys.argv[1:]]
if recon := (k := "--restorecon") in pkgs:
	pkgs.remove(k)


def cmd(line):
	print(line)
	if okgo:
		os.system(line)


# Dry-run if not running on-device, must have local copy of packages.list
if not (okgo := os.path.exists(pkg := "/data/system/packages.list")):
	pkg = "packages.list"
# Do it
with open(pkg) as f:
	while ln := f.readline():
		ln = ln.split(" ")
		if len(ln) > 10 or (pkgs and ln[0] not in pkgs):  # Something is off about this entry, OR parameters specified and this app isn't one of them
			continue
		ln[3] = ln[3].replace("/data/user/0/", "/data/data/")  # Translate explicit user to active user
		cmd(f"chown -R {ln[1]}:{ln[1]} {ln[3]}")  # Do everything
		if cache := (x for x in (ln[3] + "/cache", ln[3] + "/code_cache") if os.path.exists(x)):  # But then special treatment for caches
			cmd(f"chgrp -R {int(ln[1]) + 10000} {' '.join(cache)}")
		if recon:  # Optionally also SELinux restorecon
			cmd(f"restorecon -RDF {ln[3]}")
print("Done.")
