# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-dir
%global full_version 0.27.0
%global pkgname gix-dir-0.27

Name:           rust-gix-dir-0.27
Version:        0.27.0
Release:        %autorelease
Summary:        Rust crate "gix-dir"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:20098fba2b9c6e29361ccb4c0379d42dfb81fc7f86f7ab11f2dff4528c0bf01f
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(gix-discover-0.53/default) >= 0.53.0
Requires:       crate(gix-fs-0.21/default) >= 0.21.2
Requires:       crate(gix-ignore-0.21/default) >= 0.21.1
Requires:       crate(gix-index-0.53/default) >= 0.53.0
Requires:       crate(gix-object-0.62/default) >= 0.62.0
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(gix-pathspec-0.18/default) >= 0.18.1
Requires:       crate(gix-trace-0.1/default) >= 0.1.20
Requires:       crate(gix-utils-0.3/bstr) >= 0.3.3
Requires:       crate(gix-utils-0.3/default) >= 0.3.3
Requires:       crate(gix-worktree-0.54) >= 0.54.0
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-dir"

%package     -n %{name}+sha1
Summary:        The gitoxide project dealing with directory walks - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-index-0.53/sha1) >= 0.53.0
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-dir crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project dealing with directory walks - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-index-0.53/sha256) >= 0.53.0
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-dir crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
