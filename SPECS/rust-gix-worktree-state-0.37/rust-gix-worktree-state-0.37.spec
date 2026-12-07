# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-worktree-state
%global full_version 0.37.0
%global pkgname gix-worktree-state-0.37

Name:           rust-gix-worktree-state-0.37
Version:        0.37.0
Release:        %autorelease
Summary:        Rust crate "gix-worktree-state"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:18abf655ef8b8467657ac64b337171a9f4612ca6a421858a765857584beec9e8
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(gix-error-0.5/bstr) >= 0.5.2
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-filter-0.36/default) >= 0.36.1
Requires:       crate(gix-fs-0.24/default) >= 0.24.1
Requires:       crate(gix-index-0.58/default) >= 0.58.0
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-parallel-0.50/default) >= 0.50.0
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Requires:       crate(gix-utils-0.5/default) >= 0.5.1
Requires:       crate(gix-utils-0.5/interrupt) >= 0.5.1
Requires:       crate(gix-utils-0.5/progress) >= 0.5.1
Requires:       crate(gix-worktree-0.59/attributes) >= 0.59.0
Requires:       crate(io-close-0.3/default) >= 0.3.7

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-worktree-state"

%package     -n %{name}+sha1
Summary:        The gitoxide project implementing setting the worktree to a particular state - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-index-0.58/sha1) >= 0.58.0
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-worktree-state crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project implementing setting the worktree to a particular state - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-index-0.58/sha256) >= 0.58.0
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-worktree-state crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
