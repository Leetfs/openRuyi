# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-worktree-state
%global full_version 0.32.0
%global pkgname gix-worktree-state-0.32

Name:           rust-gix-worktree-state-0.32
Version:        0.32.0
Release:        %autorelease
Summary:        Rust crate "gix-worktree-state"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:c0f926b6a249bdb0086b307c704b7abd9d643e08f98040efe6467f00bb6d2ef5
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(gix-features-0.48/default) >= 0.48.1
Requires:       crate(gix-filter-0.32/default) >= 0.32.0
Requires:       crate(gix-fs-0.21/default) >= 0.21.2
Requires:       crate(gix-index-0.53/default) >= 0.53.0
Requires:       crate(gix-object-0.62/default) >= 0.62.0
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(gix-worktree-0.54/attributes) >= 0.54.0
Requires:       crate(io-close-0.3/default) >= 0.3.7
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-worktree-state"

%package     -n %{name}+parallel
Summary:        The gitoxide project implementing setting the worktree to a particular state - feature "parallel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-features-0.48/parallel) >= 0.48.1
Provides:       crate(%{pkgname}/parallel) = %{version}

%description -n %{name}+parallel
This metapackage enables feature "parallel" for the Rust gix-worktree-state crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        The gitoxide project implementing setting the worktree to a particular state - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-index-0.53/sha1) >= 0.53.0
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-worktree-state crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project implementing setting the worktree to a particular state - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-index-0.53/sha256) >= 0.53.0
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-worktree-state crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
