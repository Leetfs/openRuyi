# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-index
%global full_version 0.58.0
%global pkgname gix-index-0.58

Name:           rust-gix-index-0.58
Version:        0.58.0
Release:        %autorelease
Summary:        Rust crate "gix-index"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:06bfc736774a623307eda890c918d308ef5acd37402bde2d6768fccb1f6ecb5d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bitflags-2/default) >= 2.0.0
Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(filetime-0.2/default) >= 0.2.29
Requires:       crate(fnv-1/default) >= 1.0.7
Requires:       crate(gix-bitmap-0.6/default) >= 0.6.1
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-fs-0.24/default) >= 0.24.1
Requires:       crate(gix-hash-0.28/default) >= 0.28.1
Requires:       crate(gix-lock-26/default) >= 26.0.0
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-parallel-0.50/default) >= 0.50.0
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Requires:       crate(gix-traverse-0.64/default) >= 0.64.0
Requires:       crate(gix-utils-0.5/default) >= 0.5.1
Requires:       crate(gix-utils-0.5/progress) >= 0.5.1
Requires:       crate(gix-validate-0.13/default) >= 0.13.1
Requires:       crate(hashbrown-0.17/default) >= 0.17.1
Requires:       crate(itoa-1/default) >= 1.0.17
Requires:       crate(libc-0.2/default) >= 0.2.186
Requires:       crate(memmap2-0.9/default) >= 0.9.11
Requires:       crate(rustix-1/fs) >= 1.1.2
Requires:       crate(rustix-1/std) >= 1.1.2
Requires:       crate(smallvec-1/default) >= 1.15.1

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

%package     -n %{name}+serde
Summary:        Work-in-progress crate of the gitoxide project dedicated implementing the git index file - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/serde) >= 0.28.1
Requires:       crate(serde-1/derive) >= 1.0.114
Requires:       crate(smallvec-1/serde) >= 1.15.1
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-index crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Work-in-progress crate of the gitoxide project dedicated implementing the git index file - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-index crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Work-in-progress crate of the gitoxide project dedicated implementing the git index file - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-index crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
