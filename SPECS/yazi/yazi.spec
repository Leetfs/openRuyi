# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           yazi
Version:        26.9.1
Release:        %autorelease
Summary:        Blazing fast terminal file manager written in Rust
License:        MIT
URL:            https://yazi-rs.github.io
VCS:            git:https://github.com/sxyazi/yazi.git
#!RemoteAsset:  sha256:66857f1b670469daf258edd0bb2ea51d9ad3e2cab4eea9684028c80059fd6862
Source:         https://github.com/sxyazi/yazi/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:    rust

# Drop [patch.crates-io] git override for ratatui-core so offline RPM builds use packaged rust-ratatui-core-0.1.
Patch2000:      2000-use-packaged-ratatui-core.patch

BuildRequires:  cargo >= 1.95.0
BuildRequires:  desktop-file-utils
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  rust >= 1.95.0
BuildRequires:  rust-rpm-macros
# Use our jemalloc instead of vendored one for rva23
BuildRequires:  pkgconfig(jemalloc)
BuildRequires:  crate(ansi-to-tui-8/default) >= 8.0.1
BuildRequires:  crate(anyhow-1/default) >= 1.0.104
BuildRequires:  crate(arc-swap-1/default) >= 1.9.2
BuildRequires:  crate(arc-swap-1/serde) >= 1.9.2
BuildRequires:  crate(async-priority-channel-0.2/default) >= 0.2.0
BuildRequires:  crate(base64-0.23/default) >= 0.23.1
BuildRequires:  crate(bitflags-2/default) >= 2.13.1
BuildRequires:  crate(bitflags-2/serde) >= 2.13.1
BuildRequires:  crate(cfg-aliases-0.2/default) >= 0.2.2
BuildRequires:  crate(chrono-0.4/default) >= 0.4.45
BuildRequires:  crate(clap-4/default) >= 4.6.6
BuildRequires:  crate(clap-4/derive) >= 4.6.6
BuildRequires:  crate(clap-complete-4/default) >= 4.6.9
BuildRequires:  crate(clap-complete-fig-4/default) >= 4.5.2
BuildRequires:  crate(clap-complete-nushell-4/default) >= 4.6.2
BuildRequires:  crate(clipboard-win-5/default) >= 5.4.1
BuildRequires:  crate(compact-str-0.10/default) >= 0.10.0
BuildRequires:  crate(compact-str-0.10/serde) >= 0.10.0
BuildRequires:  crate(core-foundation-sys-0.8/default) >= 0.8.7
BuildRequires:  crate(data-encoding-2/default) >= 2.11.1
BuildRequires:  crate(deadpool-0.13) >= 0.13.1
BuildRequires:  crate(deadpool-0.13/managed) >= 0.13.1
BuildRequires:  crate(deadpool-0.13/rt-tokio-1) >= 0.13.1
BuildRequires:  crate(dirs-6/default) >= 6.0.0
BuildRequires:  crate(ds-parser-0.4/default) >= 0.4.0
BuildRequires:  crate(dyn-clone-1/default) >= 1.0.20
BuildRequires:  crate(either-1/default) >= 1.18.0
BuildRequires:  crate(fdlimit-0.3/default) >= 0.3.0
BuildRequires:  crate(foldhash-0.2/default) >= 0.2.0
BuildRequires:  crate(futures-0.3/default) >= 0.3.34
BuildRequires:  crate(globset-0.4/default) >= 0.4.20
BuildRequires:  crate(hashbrown-0.17/default) >= 0.17.1
BuildRequires:  crate(hashbrown-0.17/serde) >= 0.17.1
BuildRequires:  crate(http-body-util-0.1/default) >= 0.1.5
BuildRequires:  crate(hyper-1/client) >= 1.11.1
BuildRequires:  crate(hyper-1/default) >= 1.11.1
BuildRequires:  crate(hyper-1/http1) >= 1.11.1
BuildRequires:  crate(hyper-util-0.1/default) >= 0.1.20
BuildRequires:  crate(hyper-util-0.1/tokio) >= 0.1.20
BuildRequires:  crate(image-0.25) >= 0.25.10
BuildRequires:  crate(image-0.25/bmp) >= 0.25.10
BuildRequires:  crate(image-0.25/dds) >= 0.25.10
BuildRequires:  crate(image-0.25/exr) >= 0.25.10
BuildRequires:  crate(image-0.25/ff) >= 0.25.10
BuildRequires:  crate(image-0.25/gif) >= 0.25.10
BuildRequires:  crate(image-0.25/hdr) >= 0.25.10
BuildRequires:  crate(image-0.25/ico) >= 0.25.10
BuildRequires:  crate(image-0.25/jpeg) >= 0.25.10
BuildRequires:  crate(image-0.25/png) >= 0.25.10
BuildRequires:  crate(image-0.25/pnm) >= 0.25.10
BuildRequires:  crate(image-0.25/qoi) >= 0.25.10
BuildRequires:  crate(image-0.25/tga) >= 0.25.10
BuildRequires:  crate(image-0.25/tiff) >= 0.25.10
BuildRequires:  crate(image-0.25/webp) >= 0.25.10
BuildRequires:  crate(indexmap-2/default) >= 2.14.1
BuildRequires:  crate(indexmap-2/serde) >= 2.14.1
BuildRequires:  crate(inventory-0.3/default) >= 0.3.24
BuildRequires:  crate(libc-0.2/default) >= 0.2.189
BuildRequires:  crate(log-0.4/default) >= 0.4.34
BuildRequires:  crate(log-0.4/release-max-level-off) >= 0.4.34
BuildRequires:  crate(lru-0.18/default) >= 0.18.3
BuildRequires:  crate(memchr-2/default) >= 2.8.3
BuildRequires:  crate(mlua-0.12/anyhow) >= 0.12.1
BuildRequires:  crate(mlua-0.12/async) >= 0.12.1
BuildRequires:  crate(mlua-0.12/default) >= 0.12.1
BuildRequires:  crate(mlua-0.12/error-send) >= 0.12.1
BuildRequires:  crate(mlua-0.12/lua55) >= 0.12.1
BuildRequires:  crate(mlua-0.12/macros) >= 0.12.1
BuildRequires:  crate(mlua-0.12/serde) >= 0.12.1
BuildRequires:  crate(mlua-0.12/vendored) >= 0.12.1
BuildRequires:  crate(moxcms-0.9/default) >= 0.9.0
BuildRequires:  crate(notify-8) >= 8.2.0
BuildRequires:  crate(notify-8/macos-fsevent) >= 8.2.0
BuildRequires:  crate(objc2-0.6/default) >= 0.6.4
BuildRequires:  crate(ordered-float-5/default) >= 5.5.0
BuildRequires:  crate(ordered-float-5/serde) >= 5.5.0
BuildRequires:  crate(palette-0.7) >= 0.7.7
BuildRequires:  crate(parking-lot-0.12/default) >= 0.12.5
BuildRequires:  crate(paste-1/default) >= 1.0.15
BuildRequires:  crate(percent-encoding-2/default) >= 2.3.2
BuildRequires:  crate(proc-macro2-1/default) >= 1.0.0
BuildRequires:  crate(quantette-0.6) >= 0.6.0
BuildRequires:  crate(quote-1/default) >= 1.0.47
BuildRequires:  crate(rand-0.10) >= 0.10.2
BuildRequires:  crate(rand-0.10/std) >= 0.10.2
BuildRequires:  crate(rand-0.10/sys-rng) >= 0.10.2
BuildRequires:  crate(ratatui-core-0.1) >= 0.1.2
BuildRequires:  crate(ratatui-core-0.1/layout-cache) >= 0.1.2
BuildRequires:  crate(ratatui-core-0.1/serde) >= 0.1.2
BuildRequires:  crate(ratatui-core-0.1/std) >= 0.1.2
BuildRequires:  crate(ratatui-core-0.1/underline-color) >= 0.1.2
BuildRequires:  crate(ratatui-widgets-0.3) >= 0.3.2
BuildRequires:  crate(ratatui-widgets-0.3/std) >= 0.3.2
BuildRequires:  crate(ratatui-widgets-0.3/unstable-rendered-line-info) >= 0.3.2
BuildRequires:  crate(regex-1/default) >= 1.13.1
BuildRequires:  crate(regex-syntax-0.8/default) >= 0.8.11
BuildRequires:  crate(reqwest-0.13) >= 0.13.4
BuildRequires:  crate(reqwest-0.13/rustls-no-provider) >= 0.13.4
BuildRequires:  crate(reqwest-0.13/stream) >= 0.13.4
BuildRequires:  crate(russh-0.63) >= 0.63.1
BuildRequires:  crate(russh-0.63/ring) >= 0.63.1
BuildRequires:  crate(russh-0.63/rsa) >= 0.63.1
BuildRequires:  crate(rustix-1) >= 1.1.4
BuildRequires:  crate(rustix-1/event) >= 1.1.4
BuildRequires:  crate(rustix-1/fs) >= 1.1.4
BuildRequires:  crate(rustix-1/mm) >= 1.1.4
BuildRequires:  crate(rustix-1/shm) >= 1.1.4
BuildRequires:  crate(rustix-1/std) >= 1.1.4
BuildRequires:  crate(rustix-1/stdio) >= 1.1.4
BuildRequires:  crate(rustix-1/termios) >= 1.1.4
BuildRequires:  crate(rustls-0.23) >= 0.23.43
BuildRequires:  crate(rustls-0.23/ring) >= 0.23.43
BuildRequires:  crate(rustls-0.23/std) >= 0.23.43
BuildRequires:  crate(scopeguard-1/default) >= 1.2.0
BuildRequires:  crate(serde-1/default) >= 1.0.229
BuildRequires:  crate(serde-1/derive) >= 1.0.229
BuildRequires:  crate(serde-json-1/default) >= 1.0.151
BuildRequires:  crate(serde-with-3/default) >= 3.22.0
BuildRequires:  crate(signal-hook-0.4/default) >= 0.4.4
BuildRequires:  crate(signal-hook-tokio-0.4/default) >= 0.4.0
BuildRequires:  crate(signal-hook-tokio-0.4/futures-v0-3) >= 0.4.0
BuildRequires:  crate(strum-0.28/default) >= 0.28.0
BuildRequires:  crate(strum-0.28/derive) >= 0.28.0
BuildRequires:  crate(syn-3/default) >= 3.0.4
BuildRequires:  crate(syn-3/full) >= 3.0.4
BuildRequires:  crate(syntect-5) >= 5.3.0
BuildRequires:  crate(syntect-5/parsing) >= 5.3.0
BuildRequires:  crate(syntect-5/plist-load) >= 5.3.0
BuildRequires:  crate(syntect-5/regex-onig) >= 5.3.0
BuildRequires:  crate(thiserror-2/default) >= 2.0.20
BuildRequires:  crate(tikv-jemallocator-0.7/default) >= 0.7.0
BuildRequires:  crate(tokio-1/default) >= 1.53.1
BuildRequires:  crate(tokio-1/full) >= 1.53.1
BuildRequires:  crate(tokio-stream-0.1/default) >= 0.1.19
BuildRequires:  crate(tokio-util-0.7/default) >= 0.7.19
BuildRequires:  crate(toml-1/default) >= 1.1.4
BuildRequires:  crate(tracing-0.1/default) >= 0.1.44
BuildRequires:  crate(tracing-0.1/max-level-debug) >= 0.1.44
BuildRequires:  crate(tracing-0.1/release-max-level-off) >= 0.1.44
BuildRequires:  crate(tracing-appender-0.2/default) >= 0.2.5
BuildRequires:  crate(tracing-core-0.1/default) >= 0.1.36
BuildRequires:  crate(tracing-subscriber-0.3/default) >= 0.3.23
BuildRequires:  crate(tracing-subscriber-0.3/env-filter) >= 0.3.23
BuildRequires:  crate(trash-5/default) >= 5.2.6
BuildRequires:  crate(twox-hash-2) >= 2.1.4
BuildRequires:  crate(twox-hash-2/random) >= 2.1.4
BuildRequires:  crate(twox-hash-2/std) >= 2.1.4
BuildRequires:  crate(twox-hash-2/xxhash3-128) >= 2.1.4
BuildRequires:  crate(typed-path-0.12/default) >= 0.12.3
BuildRequires:  crate(uds-windows-1/default) >= 1.2.1
BuildRequires:  crate(unicode-normalization-0.1/default) >= 0.1.25
BuildRequires:  crate(unicode-segmentation-1/default) >= 1.13.3
BuildRequires:  crate(unicode-width-0.2) >= 0.2.2
BuildRequires:  crate(uzers-0.12/default) >= 0.12.2
BuildRequires:  crate(vergen-gitcl-10/build) >= 10.0.1
BuildRequires:  crate(vergen-gitcl-10/default) >= 10.0.1
BuildRequires:  crate(vergen-gitcl-10/rustc) >= 10.0.1
BuildRequires:  crate(windows-0.62/default) >= 0.62.2
BuildRequires:  crate(windows-0.62/win32-foundation) >= 0.62.2
BuildRequires:  crate(windows-0.62/win32-storage-enhancedstorage) >= 0.62.2
BuildRequires:  crate(windows-0.62/win32-system-com) >= 0.62.2
BuildRequires:  crate(windows-0.62/win32-system-com-structuredstorage) >= 0.62.2
BuildRequires:  crate(windows-0.62/win32-system-systemservices) >= 0.62.2
BuildRequires:  crate(windows-0.62/win32-system-variant) >= 0.62.2
BuildRequires:  crate(windows-0.62/win32-ui-shell-propertiessystem) >= 0.62.2
BuildRequires:  crate(windows-sys-0.61/default) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-foundation) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-globalization) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-security) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-storage-filesystem) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-console) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-io) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-jobobjects) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-memory) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-system-threading) >= 0.61.2
BuildRequires:  crate(windows-sys-0.61/win32-ui-shell) >= 0.61.2
BuildRequires:  crate(yazi-prebuilt-0.1/default) >= 0.1.0
# Additional dependencies required by OBS builds.
BuildRequires:  crate(generic-array-0.14/default) >= 0.14.9
BuildRequires:  crate(jni-sys-0.4/default) >= 0.4.1

Requires:       file

%description
Yazi is a terminal file manager written in Rust, based on non-blocking async I/O.
It provides a fast and customizable file management experience for terminal
workflows.

%build -p
export CARGO_FEATURE_UNPREFIXED_MALLOC_ON_SUPPORTED_PLATFORMS=1
export JEMALLOC_OVERRIDE=%{_libdir}/libjemalloc.so
# We need these shell completions to be generated during build
export YAZI_GEN_COMPLETIONS=1

%install -a
install -Dm0755 target/release/yazi %{buildroot}%{_bindir}/yazi
install -Dm0755 target/release/ya %{buildroot}%{_bindir}/ya

install -Dm0644 yazi-boot/completions/yazi.bash %{buildroot}%{_datadir}/bash-completion/completions/yazi
install -Dm0644 yazi-cli/completions/ya.bash %{buildroot}%{_datadir}/bash-completion/completions/ya
install -Dm0644 yazi-boot/completions/yazi.fish %{buildroot}%{_datadir}/fish/vendor_completions.d/yazi.fish
install -Dm0644 yazi-cli/completions/ya.fish %{buildroot}%{_datadir}/fish/vendor_completions.d/ya.fish
install -Dm0644 yazi-boot/completions/_yazi %{buildroot}%{_datadir}/zsh/site-functions/_yazi
install -Dm0644 yazi-cli/completions/_ya %{buildroot}%{_datadir}/zsh/site-functions/_ya

install -Dm0644 assets/yazi.desktop %{buildroot}%{_datadir}/applications/yazi.desktop
install -Dm0644 assets/logo.png %{buildroot}%{_datadir}/pixmaps/yazi.png

%check
# Validate installed desktop file and verify both compiled binaries run.
desktop-file-validate %{buildroot}%{_datadir}/applications/yazi.desktop
target/release/yazi --version
target/release/ya --version

%files
%doc README.md CHANGELOG.md
%license LICENSE LICENSE-ICONS
%{_bindir}/ya
%{_bindir}/yazi
%{_datadir}/applications/yazi.desktop
%{_datadir}/bash-completion/completions/ya
%{_datadir}/bash-completion/completions/yazi
%{_datadir}/fish/vendor_completions.d/ya.fish
%{_datadir}/fish/vendor_completions.d/yazi.fish
%{_datadir}/pixmaps/yazi.png
%{_datadir}/zsh/site-functions/_ya
%{_datadir}/zsh/site-functions/_yazi

%changelog
%autochangelog
