# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-revwalk
%global full_version 0.33.0
%global pkgname gix-revwalk-0.33

Name:           rust-gix-revwalk-0.33
Version:        0.33.0
Release:        %autorelease
Summary:        Rust crate "gix-revwalk"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:8f11fe7ca2585193d3d70bbe0be175a2008d883a704cc7a55e454e113e689455
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(gix-commitgraph-0.37/default) >= 0.37.1
Requires:       crate(gix-date-0.15/default) >= 0.15.5
Requires:       crate(gix-error-0.2/default) >= 0.2.4
Requires:       crate(gix-hash-0.25/default) >= 0.25.1
Requires:       crate(gix-hashtable-0.15/default) >= 0.15.2
Requires:       crate(gix-object-0.62/default) >= 0.62.0
Requires:       crate(smallvec-1/default) >= 1.15.1
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-revwalk"

%package     -n %{name}+sha1
Summary:        Crate providing utilities for walking the revision graph - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha1) >= 0.25.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-revwalk crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Crate providing utilities for walking the revision graph - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha256) >= 0.25.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-revwalk crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
