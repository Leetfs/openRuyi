# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name igvm
%global full_version 0.5.0
%global pkgname igvm-0.5

Name:           rust-igvm-0.5
Version:        0.5.0
Release:        %autorelease
Summary:        Rust crate "igvm"
License:        MIT
URL:            https://github.com/microsoft/igvm
#!RemoteAsset:  sha256:59f77675c910030e49a3e66db299a53982893695a5cc2938d053605fc0923a94
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bitfield-struct-0.13/default) >= 0.13.0
Requires:       crate(crc32fast-1) >= 1.3.2
Requires:       crate(hex-0.4/alloc) >= 0.4.0
Requires:       crate(igvm-defs-0.5/default) >= 0.5.0
Requires:       crate(igvm-defs-0.5/unstable) >= 0.5.0
Requires:       crate(open-enum-0.5/default) >= 0.5.2
Requires:       crate(range-map-vec-0.2/default) >= 0.2.0
Requires:       crate(static-assertions-1/default) >= 1.1.0
Requires:       crate(thiserror-2/default) >= 2.0.0
Requires:       crate(tracing-0.1/default) >= 0.1.0
Requires:       crate(zerocopy-0.8/alloc) >= 0.8.14
Requires:       crate(zerocopy-0.8/default) >= 0.8.14
Requires:       crate(zerocopy-0.8/derive) >= 0.8.14

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/capi) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/igvm-c) = %{version}

%description
Source code for takopackized Rust crate "igvm"

%package     -n %{name}+corim
Summary:        Igvm crate is an implementation of a parser for the Independent Guest Virtual Machine (IGVM) file format - feature "corim"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(corim-0.1) >= 0.1.2
Requires:       crate(igvm-defs-0.5/corim) >= 0.5.0
Requires:       crate(igvm-defs-0.5/unstable) >= 0.5.0
Requires:       crate(sha2-0.11) >= 0.11.0
Requires:       crate(uuid-1) >= 1.0.0
Provides:       crate(%{pkgname}/corim) = %{version}

%description -n %{name}+corim
This metapackage enables feature "corim" for the Rust igvm crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
