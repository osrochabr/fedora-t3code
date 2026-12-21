# fedora-t3code

**Unofficial** Fedora [Copr](https://copr.fedorainfracloud.org/coprs/osrochabr/t3code/) packaging
for [T3 Code](https://github.com/pingdotgg/t3code), a desktop app for coding agents.

This project is not affiliated with, endorsed by, or maintained by T3 Tools, Inc.
T3 Code and its logos are trademarks of T3 Tools, Inc. For official downloads, see
[t3.codes](https://t3.codes). Please report packaging problems here, not upstream.

## Install

```sh
sudo dnf copr enable osrochabr/t3code
sudo dnf install t3code
```

Updates arrive through `dnf upgrade`. The package drops the marker that lets
T3 Code's in-app updater install `.deb` files, so the app leaves updates to the
package manager.

## How it works

The package repackages upstream's official `.deb` release for x86_64 and aarch64.
Upstream does not sign these files. The spec pins the SHA-256 digest GitHub reported
for each one when the version was bumped, and `%prep` fails if a download differs.
That catches files replaced later; it does not prove who published them.

1. [`update.yml`](.github/workflows/update.yml) checks for a new stable upstream release
   every six hours and commits the new `Version:` and digests once both `.deb` files
   are published.
2. The push reaches Copr through a GitHub webhook.
3. Copr runs [`.copr/Makefile`](.copr/Makefile) to expand `%autorelease` and
   `%autochangelog` with rpmautospec and build the SRPM, then builds the RPMs.

## Build locally

```sh
sudo dnf install rpm-build rpmdevtools rpmautospec
sudo dnf builddep t3code.spec
spectool -g -C ~/rpmbuild/SOURCES t3code.spec
rpmbuild -ba t3code.spec
```

## License

The packaging files are [MIT](LICENSE) licensed. T3 Code is MIT licensed by
T3 Tools, Inc.; that license does not cover its name and logos.
