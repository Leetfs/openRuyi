# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name crc-any
%global full_version 3.1.0
%global pkgname crc-any-3

Name:           rust-crc-any-3
Version:        3.1.0
Release:        %autorelease
Summary:        Rust crate "crc-any"
License:        MIT
URL:            https://magiclen.org/crc-any
#!RemoteAsset:  sha256:62952f1a7fc111311e515e41cab832c949dccecfb3cfa780a6648e8d62a275c6
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/slicing-by-8) = %{version}

%description
It also provides many built-in CRC functions for common CRC variants.
Source code for takopackized Rust crate "crc-any"

%package     -n %{name}+alloc
Summary:        This crate computes CRC values from a bit width, a polynomial, a reflection setting, an initial value, and a final XOR value - feature "alloc" and 3 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(debug-helper-0.3/default) >= 0.3.0
Provides:       crate(%{pkgname}/alloc) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/development) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+alloc
It also provides many built-in CRC functions for common CRC variants.
This metapackage enables feature "alloc" for the Rust crc-any crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default", "development", and "std" features.

%package     -n %{name}+heapless
Summary:        This crate computes CRC values from a bit width, a polynomial, a reflection setting, an initial value, and a final XOR value - feature "heapless"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(heapless-0.9/default) >= 0.9.0
Provides:       crate(%{pkgname}/heapless) = %{version}

%description -n %{name}+heapless
It also provides many built-in CRC functions for common CRC variants.
This metapackage enables feature "heapless" for the Rust crc-any crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
