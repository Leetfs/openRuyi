# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-index
%global full_version 0.53.0
%global pkgname gix-index-0.53

Name:           rust-gix-index-0.53
Version:        0.53.0
Release:        %autorelease
Summary:        Rust crate "gix-index"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:36d45f82ec5a4d7542ea595e9ad16e03e26c8cb4f221e5bc9fcdcf469f63a681
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bitflags-2/default) >= 2.0.0
Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(filetime-0.2/default) >= 0.2.29
Requires:       crate(fnv-1/default) >= 1.0.7
Requires:       crate(gix-bitmap-0.3/default) >= 0.3.2
Requires:       crate(gix-features-0.48/default) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Requires:       crate(gix-fs-0.21/default) >= 0.21.2
Requires:       crate(gix-hash-0.25/default) >= 0.25.1
Requires:       crate(gix-lock-23/default) >= 23.0.0
Requires:       crate(gix-object-0.62/default) >= 0.62.0
Requires:       crate(gix-traverse-0.59/default) >= 0.59.0
Requires:       crate(gix-utils-0.3/default) >= 0.3.3
Requires:       crate(gix-validate-0.11/default) >= 0.11.2
Requires:       crate(hashbrown-0.17/default) >= 0.17.1
Requires:       crate(itoa-1/default) >= 1.0.17
Requires:       crate(libc-0.2/default) >= 0.2.186
Requires:       crate(memmap2-0.9/default) >= 0.9.10
Requires:       crate(rustix-1/fs) >= 1.1.2
Requires:       crate(rustix-1/std) >= 1.1.2
Requires:       crate(smallvec-1/default) >= 1.15.1
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-index"

%package     -n %{name}+document-features
Summary:        Work-in-progress crate of the gitoxide project dedicated implementing the git index file - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-index crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+parallel
Summary:        Work-in-progress crate of the gitoxide project dedicated implementing the git index file - feature "parallel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-features-0.48/parallel) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Provides:       crate(%{pkgname}/parallel) = %{version}

%description -n %{name}+parallel
This metapackage enables feature "parallel" for the Rust gix-index crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Work-in-progress crate of the gitoxide project dedicated implementing the git index file - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/serde) >= 0.25.1
Requires:       crate(serde-1/derive) >= 1.0.114
Requires:       crate(smallvec-1/serde) >= 1.15.1
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-index crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Work-in-progress crate of the gitoxide project dedicated implementing the git index file - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha1) >= 0.25.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-index crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Work-in-progress crate of the gitoxide project dedicated implementing the git index file - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha256) >= 0.25.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-index crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
