# Repackages upstream's prebuilt release; nothing is compiled here.
%global debug_package %{nil}
%global __strip /bin/true
%global _build_id_links none
%global release_url https://github.com/pingdotgg/t3code/releases/download/v%{version}
# Upstream does not sign the .deb files; update.yml pins GitHub's digest per release
%global sha256_amd64 177b6ca73a4383200121d9f120a6d1120274c203c673d6f61b0d7e38d6a2c0c5
%global sha256_arm64 7aae330df9c76f5cd32a2cbc1acc56a996d16cf713ca82d5419f085116fc2b1a
%global appdir %{_libdir}/t3code
# Bundled libraries are private to the app
%global __provides_exclude_from ^%{appdir}/.*$
# npm payloads carry musl and foreign-arch variants the generator would require
%global __requires_exclude_from ^%{appdir}/resources/(app\\.asar\\.unpacked|node_modules)/.*$
%global __requires_exclude ^lib(ffmpeg|vulkan)\\.so.*$

Name:           t3code
Version:        0.1.18
Release:        %autorelease
Summary:        Desktop GUI for coding agents (unofficial package)
License:        MIT
URL:            https://t3.codes
Source0:        %{release_url}/T3-Code-%{version}-amd64.deb
Source1:        %{release_url}/T3-Code-%{version}-arm64.deb

ExclusiveArch:  x86_64 aarch64

BuildRequires:  appstream
BuildRequires:  binutils
BuildRequires:  desktop-file-utils
BuildRequires:  tar
BuildRequires:  xz

Requires:       hicolor-icon-theme
Requires:       xdg-utils
# Loaded with dlopen() at runtime
Requires:       libnotify.so.4()(64bit)
Requires:       libsecret-1.so.0()(64bit)
Requires:       libuuid.so.1()(64bit)
Requires:       libXss.so.1()(64bit)
Requires:       libXtst.so.6()(64bit)

%description
T3 Code is a desktop app for coding agents: work with your existing agent
subscriptions, review code changes and run commands in your projects.

This is an unofficial package. It repackages the upstream .deb release and is
not affiliated with, endorsed by, or maintained by T3 Tools, Inc.

%prep
%setup -q -c -T
%ifarch x86_64
deb=%{SOURCE0}; sum=%{sha256_amd64}
%else
deb=%{SOURCE1}; sum=%{sha256_arm64}
%endif
echo "$sum  $deb" | sha256sum --check --strict
ar x "$deb"
tar -xf data.tar.*
# The directory is named after the product, e.g. "T3 Code (Beta)"
mv opt/*/ app
# Upstream ships the server's compile cache readable by root only
chmod -R a+rX app
# Without this marker upstream's updater defers to the package manager
rm app/resources/package-type app/resources/apparmor-profile

%install
install -d %{buildroot}%{appdir} %{buildroot}%{_bindir}
cp -a app/. %{buildroot}%{appdir}/
ln -s %{appdir}/t3code %{buildroot}%{_bindir}/t3code
install -d %{buildroot}%{_datadir}
cp -a usr/share/icons usr/share/metainfo %{buildroot}%{_datadir}/
desktop-file-install --dir=%{buildroot}%{_datadir}/applications \
  --set-key=Exec --set-value='t3code %%U' usr/share/applications/t3code.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/t3code.desktop
appstreamcli validate --no-net %{buildroot}%{_metainfodir}/com.t3tools.t3code.metainfo.xml

%files
%license usr/share/doc/t3code/copyright
%{appdir}/
%{_bindir}/t3code
%{_datadir}/applications/t3code.desktop
%{_datadir}/icons/hicolor/*/apps/t3code.png
%{_metainfodir}/com.t3tools.t3code.metainfo.xml

%changelog
%autochangelog
