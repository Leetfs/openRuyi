# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-worktree-stream
%global full_version 0.39.0
%global pkgname gix-worktree-stream-0.39

Name:           rust-gix-worktree-stream-0.39
Version:        0.39.0
Release:        %autorelease
Summary:        Rust crate "gix-worktree-stream"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:3fe5d65793848ffb596f6c5596fd120b132038736525628227e2388ca454f64d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(gix-attributes-0.37/default) >= 0.37.1
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-filter-0.36/default) >= 0.36.1
Requires:       crate(gix-fs-0.24/default) >= 0.24.1
Requires:       crate(gix-hash-0.28/default) >= 0.28.1
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-parallel-0.50/default) >= 0.50.0
Requires:       crate(gix-parallel-0.50/parallel) >= 0.50.0
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Requires:       crate(gix-traverse-0.64/default) >= 0.64.0
Requires:       crate(gix-utils-0.5/default) >= 0.5.1
Requires:       crate(gix-utils-0.5/io-pipe) >= 0.5.1
Requires:       crate(parking-lot-0.12/default) >= 0.12.4

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-worktree-stream"

%package     -n %{name}+sha1
Summary:        Generate a byte-stream from a git-tree - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-worktree-stream crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Generate a byte-stream from a git-tree - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-worktree-stream crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
