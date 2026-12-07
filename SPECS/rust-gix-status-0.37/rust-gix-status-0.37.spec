# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-status
%global full_version 0.37.0
%global pkgname gix-status-0.37

Name:           rust-gix-status-0.37
Version:        0.37.0
Release:        %autorelease
Summary:        Rust crate "gix-status"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:31b00c359278210e3cc0803d057db1d61c5d6694c21ed9ad0b8f8f862157247a
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(filetime-0.2/default) >= 0.2.29
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-filter-0.36/default) >= 0.36.1
Requires:       crate(gix-fs-0.24/default) >= 0.24.1
Requires:       crate(gix-hash-0.28/default) >= 0.28.1
Requires:       crate(gix-index-0.58/default) >= 0.58.0
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-parallel-0.50/default) >= 0.50.0
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-pathspec-0.22/default) >= 0.22.1
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Requires:       crate(gix-utils-0.5/default) >= 0.5.1
Requires:       crate(gix-utils-0.5/interrupt) >= 0.5.1
Requires:       crate(gix-utils-0.5/progress) >= 0.5.1
Requires:       crate(gix-worktree-0.59/attributes) >= 0.59.0
Requires:       crate(hashbrown-0.16/default) >= 0.16.0
Requires:       crate(portable-atomic-1/default) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-status"

%package     -n %{name}+document-features
Summary:        The gitoxide project dealing with 'git status'-like functionality - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-status crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        The gitoxide project dealing with 'git status'-like functionality - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-status crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project dealing with 'git status'-like functionality - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-status crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+worktree-rewrites
Summary:        The gitoxide project dealing with 'git status'-like functionality - feature "worktree-rewrites"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-diff-0.70/blob) >= 0.70.0
Requires:       crate(gix-dir-0.32/default) >= 0.32.0
Provides:       crate(%{pkgname}/worktree-rewrites) = %{version}

%description -n %{name}+worktree-rewrites
This metapackage enables feature "worktree-rewrites" for the Rust gix-status crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
