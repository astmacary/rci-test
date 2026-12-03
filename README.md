# rci-test
TEST copies of the RCI apps (practice data, no notifications)

Folders: serve, productions, security, ushers, worship-arts, armor-bearers, greeters, marriage → https://astmacary.github.io/rci-test/<folder>/

Each app reads only its own test site, /sites/RCITest-<Team> (RCITest-Serve, -Productions, -Security, -ArmorBearers, -Greeters, -Ushers, -Worship, -Marriage). Push appId `rci-test` (not registered, nothing is sent). Built from the live repos by `.tools/make_test.py` (site paths, list IDs, app paths, titles, cache names, TEST banner).
