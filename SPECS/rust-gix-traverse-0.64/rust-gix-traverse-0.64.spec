# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-traverse
%global full_version 0.64.0
%global pkgname gix-traverse-0.64

Name:           rust-gix-traverse-0.64
Version:        0.64.0
Release:        %autorelease
Summary:        Rust crate "gix-traverse"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:00171e00e91508300d0361072c4eb110ec0f1322d8b95ed36887231702a38ebc
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bitflags-2/default) >= 2.0.0
Requires:       crate(gix-commitgraph-0.42/default) >= 0.42.0
Requires:       crate(gix-date-0.18/default) >= 0.18.1
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-hash-0.28/default) >= 0.28.1
Requires:       crate(gix-hashtable-0.18/default) >= 0.18.0
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-revwalk-0.38/default) >= 0.38.0
Requires:       crate(smallvec-1/default) >= 1.15.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-traverse"

%package     -n %{name}+sha1
Summary:        The gitoxide project - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-traverse crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-traverse crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
