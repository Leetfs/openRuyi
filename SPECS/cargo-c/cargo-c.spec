# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: purofle <yuguo.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cargo-c
%global full_version 0.10.28+cargo-0.101.0

Name:           cargo-c
Version:        0.10.28
Release:        %autorelease
Summary:        Helper program to build and install c-like libraries
License:        MIT
URL:            https://github.com/lu-zero/cargo-c
#!RemoteAsset:  sha256:489d4becd9fa75bf5b50af47267c88d2dcc6206a2850dc1f4f59d5e37d11e9c1
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildSystem:    rust

BuildRequires:  rust-rpm-macros
BuildRequires:  rust
BuildRequires:  pkgconfig(openssl)
# TakoPack-generated dependencies.
BuildRequires:  crate(anyhow-1/default) >= 1.0.0
BuildRequires:  crate(camino-1/default) >= 1.2.2
BuildRequires:  crate(cargo-0.101/default) >= 0.101.0
BuildRequires:  crate(cargo-platform-0.3/default) >= 0.3.1
BuildRequires:  crate(cargo-util-0.2/default) >= 0.2.0
BuildRequires:  crate(cbindgen-0.29) >= 0.29.0
BuildRequires:  crate(clap-4/cargo) >= 4.5.18
BuildRequires:  crate(clap-4/color) >= 4.5.18
BuildRequires:  crate(clap-4/default) >= 4.5.18
BuildRequires:  crate(clap-4/derive) >= 4.5.18
BuildRequires:  crate(clap-4/string) >= 4.5.18
BuildRequires:  crate(clap-4/wrap-help) >= 4.5.18
BuildRequires:  crate(clap-complete-4/default) >= 4.5.65
BuildRequires:  crate(glob-0.3/default) >= 0.3.0
BuildRequires:  crate(implib-0.6/default) >= 0.6.0
BuildRequires:  crate(itertools-0.15/default) >= 0.15.0
BuildRequires:  crate(log-0.4/default) >= 0.4.0
BuildRequires:  crate(object-0.41/pe) >= 0.41.0
BuildRequires:  crate(object-0.41/read-core) >= 0.41.0
BuildRequires:  crate(object-0.41/std) >= 0.41.0
BuildRequires:  crate(regex-1/default) >= 1.5.6
BuildRequires:  crate(semver-1/default) >= 1.0.3
BuildRequires:  crate(serde-1/default) >= 1.0.123
BuildRequires:  crate(serde-derive-1/default) >= 1.0.0
BuildRequires:  crate(serde-json-1/default) >= 1.0.62
BuildRequires:  crate(toml-1/default) >= 1.1.0
# Additional dependencies required by OBS builds.
BuildRequires:  crate(openssl-0.10/default) >= 0.10.76
BuildRequires:  crate(openssl-sys-0.9/default) >= 0.9
BuildRequires:  crate(openssl-src-300/default) >= 300.6.0
BuildRequires:  crate(defmt-1/default) >= 1.1.0

%description
Cargo applet to build and install C-ABI compatible dynamic and static libraries.
It produces and installs a correct pkg-config file, a static library and a dynamic
library, and a C header to be used by any C (and C-compatible) software.

%build -p
%ifarch riscv64
export RUST_MIN_STACK=16777216
export CARGO_PROFILE_RELEASE_OPT_LEVEL=1
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=256
%endif

%install -a
install -Dm0755 target/release/cargo-capi %{buildroot}%{_bindir}/cargo-capi
install -Dm0755 target/release/cargo-cbuild %{buildroot}%{_bindir}/cargo-cbuild
install -Dm0755 target/release/cargo-cinstall %{buildroot}%{_bindir}/cargo-cinstall
install -Dm0755 target/release/cargo-ctest %{buildroot}%{_bindir}/cargo-ctest

%files
%license LICENSE
%{_bindir}/cargo-capi
%{_bindir}/cargo-cbuild
%{_bindir}/cargo-cinstall
%{_bindir}/cargo-ctest
%exclude %{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
