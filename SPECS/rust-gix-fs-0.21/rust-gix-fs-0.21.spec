# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-fs
%global full_version 0.21.2
%global pkgname gix-fs-0.21

Name:           rust-gix-fs-0.21
Version:        0.21.2
Release:        %autorelease
Summary:        Rust crate "gix-fs"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:6cdff46db8798e47e2f727d84b9379aac5add3dd3d9d0b07bb4d7d5d640771fe
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1/default) >= 1.12.0
Requires:       crate(fastrand-2/std) >= 2.1.0
Requires:       crate(gix-features-0.48/default) >= 0.48.1
Requires:       crate(gix-features-0.48/fs-read-dir) >= 0.48.1
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(gix-utils-0.3/default) >= 0.3.3
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-fs"

%package     -n %{name}+serde
Summary:        Crate providing file system specific utilities to `gitoxide` - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/derive) >= 1.0.114
Requires:       crate(serde-1/std) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-fs crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
