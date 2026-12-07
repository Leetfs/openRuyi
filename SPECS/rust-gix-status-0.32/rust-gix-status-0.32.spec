# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-status
%global full_version 0.32.0
%global pkgname gix-status-0.32

Name:           rust-gix-status-0.32
Version:        0.32.0
Release:        %autorelease
Summary:        Rust crate "gix-status"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:aec3293f75db1212f99217832cbc70c30faeb95cefc97c7f1a17fd3bcf13a72e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(filetime-0.2/default) >= 0.2.29
Requires:       crate(gix-features-0.48/default) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Requires:       crate(gix-filter-0.32/default) >= 0.32.0
Requires:       crate(gix-fs-0.21/default) >= 0.21.2
Requires:       crate(gix-hash-0.25/default) >= 0.25.1
Requires:       crate(gix-index-0.53/default) >= 0.53.0
Requires:       crate(gix-object-0.62/default) >= 0.62.0
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(gix-pathspec-0.18/default) >= 0.18.1
Requires:       crate(gix-worktree-0.54/attributes) >= 0.54.0
Requires:       crate(portable-atomic-1/default) >= 1.0.0
Requires:       crate(thiserror-2/default) >= 2.0.18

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

%package     -n %{name}+parallel
Summary:        The gitoxide project dealing with 'git status'-like functionality - feature "parallel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-features-0.48/parallel) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Provides:       crate(%{pkgname}/parallel) = %{version}

%description -n %{name}+parallel
This metapackage enables feature "parallel" for the Rust gix-status crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        The gitoxide project dealing with 'git status'-like functionality - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha1) >= 0.25.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-status crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project dealing with 'git status'-like functionality - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha256) >= 0.25.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-status crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+worktree-rewrites
Summary:        The gitoxide project dealing with 'git status'-like functionality - feature "worktree-rewrites"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-diff-0.65/blob) >= 0.65.0
Requires:       crate(gix-dir-0.27/default) >= 0.27.0
Provides:       crate(%{pkgname}/worktree-rewrites) = %{version}

%description -n %{name}+worktree-rewrites
This metapackage enables feature "worktree-rewrites" for the Rust gix-status crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
