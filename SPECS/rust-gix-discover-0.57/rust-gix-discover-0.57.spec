# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-discover
%global full_version 0.57.1
%global pkgname gix-discover-0.57

Name:           rust-gix-discover-0.57
Version:        0.57.1
Release:        %autorelease
Summary:        Rust crate "gix-discover"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:4a0875f4e5408713fcf92265973cc38bf9dc5a93384ce218beba0572b7785a03
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(bstr-1/unicode) >= 1.12.0
Requires:       crate(dunce-1/default) >= 1.0.3
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-fs-0.24/default) >= 0.24.1
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-ref-0.69/default) >= 0.69.1
Requires:       crate(gix-sec-0.16/default) >= 0.16.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-discover"

%package     -n %{name}+sha1
Summary:        Discover git repositories and check if a directory is a git repository - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-ref-0.69/sha1) >= 0.69.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-discover crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Discover git repositories and check if a directory is a git repository - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-ref-0.69/sha256) >= 0.69.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-discover crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
