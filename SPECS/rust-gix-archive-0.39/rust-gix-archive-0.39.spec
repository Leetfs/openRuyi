# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-archive
%global full_version 0.39.0
%global pkgname gix-archive-0.39

Name:           rust-gix-archive-0.39
Version:        0.39.0
Release:        %autorelease
Summary:        Rust crate "gix-archive"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:cb5fef3fbef9788069016ae1b18e899ac22a508387f9935bb8185c280ef01333
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(gix-date-0.18/default) >= 0.18.1
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-worktree-stream-0.39/default) >= 0.39.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "gix-archive"

%package     -n %{name}+default
Summary:        Archive generation from of a worktree stream - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/tar) = %{version}
Requires:       crate(%{pkgname}/tar-gz) = %{version}
Requires:       crate(%{pkgname}/zip) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust gix-archive crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+document-features
Summary:        Archive generation from of a worktree stream - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-archive crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Archive generation from of a worktree stream - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-worktree-stream-0.39/sha1) >= 0.39.0
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-archive crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Archive generation from of a worktree stream - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-worktree-stream-0.39/sha256) >= 0.39.0
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-archive crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tar
Summary:        Archive generation from of a worktree stream - feature "tar"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(tar-0.4/default) >= 0.4.46
Provides:       crate(%{pkgname}/tar) = %{version}

%description -n %{name}+tar
This metapackage enables feature "tar" for the Rust gix-archive crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tar-gz
Summary:        Archive generation from of a worktree stream - feature "tar_gz"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/tar) = %{version}
Requires:       crate(flate2-1/zlib-rs) >= 1.1.9
Provides:       crate(%{pkgname}/tar-gz) = %{version}

%description -n %{name}+tar-gz
This metapackage enables feature "tar_gz" for the Rust gix-archive crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zip
Summary:        Archive generation from of a worktree stream - feature "zip"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(flate2-1/zlib-rs) >= 1.1.9
Requires:       crate(rawzip-0.4/default) >= 0.4.3
Provides:       crate(%{pkgname}/zip) = %{version}

%description -n %{name}+zip
This metapackage enables feature "zip" for the Rust gix-archive crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
