# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-dir
%global full_version 0.32.0
%global pkgname gix-dir-0.32

Name:           rust-gix-dir-0.32
Version:        0.32.0
Release:        %autorelease
Summary:        Rust crate "gix-dir"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:af939f21c65d4f15457c72d08c874d454893185c51a3596e3c2bd3d9c567618d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(gix-discover-0.57/default) >= 0.57.1
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-fs-0.24/default) >= 0.24.1
Requires:       crate(gix-ignore-0.24/default) >= 0.24.0
Requires:       crate(gix-index-0.58/default) >= 0.58.0
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-pathspec-0.22/default) >= 0.22.1
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Requires:       crate(gix-utils-0.5/bstr) >= 0.5.1
Requires:       crate(gix-utils-0.5/default) >= 0.5.1
Requires:       crate(gix-worktree-0.59) >= 0.59.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-dir"

%package     -n %{name}+sha1
Summary:        The gitoxide project dealing with directory walks - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-index-0.58/sha1) >= 0.58.0
Requires:       crate(gix-worktree-0.59/sha1) >= 0.59.0
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-dir crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project dealing with directory walks - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-index-0.58/sha256) >= 0.58.0
Requires:       crate(gix-worktree-0.59/sha256) >= 0.59.0
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-dir crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
