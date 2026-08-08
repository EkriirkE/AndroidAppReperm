#!/usr/bin/env python
# --------========########========--------
# Reset Android app permissions in the /data/data foler
# 2025-03-06	Erik Johnson - EkriirkE
#
# Iterates the /data/system/packages.list file to get (and reset) the proper group permissions of each app folder
# Run:
# 	python reperm.py
#
# Run only for app X X X...  (1 app fer argument)
# 	python reperm.py com.whatsapp
#
# Also restore SELinux contexts
# 	python reperm.py --restorecon
# --------========########========--------
import os
import sys

pkgs = sys.argv[1:]
if recon := (k := "--restorecon") in pkgs:
	pkgs.remove(k)

if not (okgo := os.path.exists(pkg := "/data/system/packages.list")):
	pkg = "packages.list"
with open(pkg) as f:
	while ln := f.readline():
		ln = ln.split(" ")
		if len(ln) > 10 or (pkgs and ln[0] not in pkgs):
			continue
		ln[3] = ln[3].replace("/data/user/0/", "/data/data/")
		cmd = f"chown -R {ln[1]}:{ln[1]} {ln[3]}"
		print(cmd)
		if okgo:
			os.system(cmd)
		if x := [x for x in [ln[3] + "/cache", ln[3] + "/code_cache"] if os.path.exists(x)]:
			cmd = f"chgrp -R {int(ln[1]) + 10000} {' '.join(x)}"
			print(cmd)
			if okgo:
				os.system(cmd)
		if recon:
			cmd = f"restorecon -R {ln[3]}"
			print(cmd)
			if okgo:
				os.system(cmd)
print("Done.")
