# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-worktree-stream
%global full_version 0.34.0
%global pkgname gix-worktree-stream-0.34

Name:           rust-gix-worktree-stream-0.34
Version:        0.34.0
Release:        %autorelease
Summary:        Rust crate "gix-worktree-stream"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:55f3a878c89a05470ad98c644b0015777c530da24854dd29e41fe4f41176840f
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(gix-attributes-0.33/default) >= 0.33.2
Requires:       crate(gix-error-0.2/default) >= 0.2.4
Requires:       crate(gix-features-0.48/default) >= 0.48.1
Requires:       crate(gix-features-0.48/io-pipe) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Requires:       crate(gix-filter-0.32/default) >= 0.32.0
Requires:       crate(gix-fs-0.21/default) >= 0.21.2
Requires:       crate(gix-hash-0.25/default) >= 0.25.1
Requires:       crate(gix-object-0.62/default) >= 0.62.0
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(gix-traverse-0.59/default) >= 0.59.0
Requires:       crate(parking-lot-0.12/default) >= 0.12.4

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-worktree-stream"

%package     -n %{name}+sha1
Summary:        Generate a byte-stream from a git-tree - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha1) >= 0.25.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-worktree-stream crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Generate a byte-stream from a git-tree - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha256) >= 0.25.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-worktree-stream crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
