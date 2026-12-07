# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-zlib
%global full_version 0.4.1
%global pkgname gix-zlib-0.4

Name:           rust-gix-zlib-0.4
Version:        0.4.1
Release:        %autorelease
Summary:        Rust crate "gix-zlib"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:81a49a8b263d2a140f1c178ff93375b8d4cc7b1d3252cd87ce1ca88bce62b9b9
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(gix-error-0.5/default) >= 0.5.3
Requires:       crate(zlib-rs-0.6/default) >= 0.6.2

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-zlib"

%package     -n %{name}+serde
Summary:        Zlib-rs streaming compression and decompression utilities used by gitoxide - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-zlib crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sirocco
Summary:        Zlib-rs streaming compression and decompression utilities used by gitoxide - feature "sirocco"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(sirocco-0.3/default) >= 0.3.1
Provides:       crate(%{pkgname}/sirocco) = %{version}

%description -n %{name}+sirocco
This metapackage enables feature "sirocco" for the Rust gix-zlib crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
