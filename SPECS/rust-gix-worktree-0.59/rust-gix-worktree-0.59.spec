# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-worktree
%global full_version 0.59.0
%global pkgname gix-worktree-0.59

Name:           rust-gix-worktree-0.59
Version:        0.59.0
Release:        %autorelease
Summary:        Rust crate "gix-worktree"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:fe92aec0a25cf073394492a6ee2aa4d27632acde91a653d34de0e4da6afb485d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-fs-0.24/default) >= 0.24.1
Requires:       crate(gix-glob-0.29/default) >= 0.29.1
Requires:       crate(gix-hash-0.28/default) >= 0.28.1
Requires:       crate(gix-ignore-0.24/default) >= 0.24.0
Requires:       crate(gix-index-0.58/default) >= 0.58.0
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-path-0.14/default) >= 0.14.1

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "gix-worktree"

%package     -n %{name}+add
Summary:        The gitoxide project for shared worktree related types and utilities - feature "add"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-validate-0.13/default) >= 0.13.1
Provides:       crate(%{pkgname}/add) = %{version}

%description -n %{name}+add
This metapackage enables feature "add" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+attributes
Summary:        The gitoxide project for shared worktree related types and utilities - feature "attributes" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-attributes-0.37/default) >= 0.37.1
Requires:       crate(gix-validate-0.13/default) >= 0.13.1
Provides:       crate(%{pkgname}/attributes) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+attributes
This metapackage enables feature "attributes" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+document-features
Summary:        The gitoxide project for shared worktree related types and utilities - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+gix-utils
Summary:        The gitoxide project for shared worktree related types and utilities - feature "gix-utils"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-utils-0.5/default) >= 0.5.1
Provides:       crate(%{pkgname}/gix-utils) = %{version}

%description -n %{name}+gix-utils
This metapackage enables feature "gix-utils" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+remove
Summary:        The gitoxide project for shared worktree related types and utilities - feature "remove"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(dua-core-4/default) >= 4.1.0
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Requires:       crate(gix-utils-0.5/progress) >= 0.5.1
Provides:       crate(%{pkgname}/remove) = %{version}

%description -n %{name}+remove
This metapackage enables feature "remove" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        The gitoxide project for shared worktree related types and utilities - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bstr-1/serde) >= 1.12.0
Requires:       crate(gix-attributes-0.37/serde) >= 0.37.1
Requires:       crate(gix-hash-0.28/serde) >= 0.28.1
Requires:       crate(gix-ignore-0.24/serde) >= 0.24.0
Requires:       crate(gix-index-0.58/serde) >= 0.58.0
Requires:       crate(gix-object-0.66/serde) >= 0.66.1
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        The gitoxide project for shared worktree related types and utilities - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project for shared worktree related types and utilities - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-worktree crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
