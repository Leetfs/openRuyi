# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name palette
%global full_version 0.7.7
%global pkgname palette-0.7

Name:           rust-palette-0.7
Version:        0.7.7
Release:        %autorelease
Summary:        Rust crate "palette"
License:        MIT OR Apache-2.0
URL:            https://github.com/Ogeon/palette
#!RemoteAsset:  sha256:ddeed8580d347d2abf3dcf06a5f0b3dc020258338526b277847cd4248a70fc64
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(palette-derive-0.7/default) >= 0.7.7
Requires:       crate(palette-math-0.7) >= 0.7.7

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "palette"

%package     -n %{name}+alloc
Summary:        Convert and manage colors with a focus on correctness, flexibility and ease of use - feature "alloc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(palette-math-0.7/alloc) >= 0.7.7
Provides:       crate(%{pkgname}/alloc) = %{version}

%description -n %{name}+alloc
This metapackage enables feature "alloc" for the Rust palette crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+approx
Summary:        Convert and manage colors with a focus on correctness, flexibility and ease of use - feature "approx"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(approx-0.5) >= 0.5.0
Provides:       crate(%{pkgname}/approx) = %{version}

%description -n %{name}+approx
This metapackage enables feature "approx" for the Rust palette crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+bytemuck
Summary:        Convert and manage colors with a focus on correctness, flexibility and ease of use - feature "bytemuck"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bytemuck-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/bytemuck) = %{version}

%description -n %{name}+bytemuck
This metapackage enables feature "bytemuck" for the Rust palette crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Convert and manage colors with a focus on correctness, flexibility and ease of use - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/approx) = %{version}
Requires:       crate(%{pkgname}/named-from-str) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust palette crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+find-crate
Summary:        Convert and manage colors with a focus on correctness, flexibility and ease of use - feature "find-crate"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(palette-derive-0.7/find-crate) >= 0.7.7
Provides:       crate(%{pkgname}/find-crate) = %{version}

%description -n %{name}+find-crate
This metapackage enables feature "find-crate" for the Rust palette crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+libm
Summary:        Convert and manage colors with a focus on correctness, flexibility and ease of use - feature "libm"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(libm-0.2) >= 0.2.1
Requires:       crate(palette-math-0.7/libm) >= 0.7.7
Provides:       crate(%{pkgname}/libm) = %{version}

%description -n %{name}+libm
This metapackage enables feature "libm" for the Rust palette crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+phf
Summary:        Convert and manage colors with a focus on correctness, flexibility and ease of use - feature "phf" and 2 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(phf-0.13) >= 0.13.1
Provides:       crate(%{pkgname}/named) = %{version}
Provides:       crate(%{pkgname}/named-from-str) = %{version}
Provides:       crate(%{pkgname}/phf) = %{version}

%description -n %{name}+phf
This metapackage enables feature "phf" for the Rust palette crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "named", and "named_from_str" features.

%package     -n %{name}+rand
Summary:        Convert and manage colors with a focus on correctness, flexibility and ease of use - feature "rand" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rand-0.8) >= 0.8.0
Provides:       crate(%{pkgname}/rand) = %{version}
Provides:       crate(%{pkgname}/random) = %{version}

%description -n %{name}+rand
This metapackage enables feature "rand" for the Rust palette crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "random" feature.

%package     -n %{name}+serde
Summary:        Convert and manage colors with a focus on correctness, flexibility and ease of use - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/default) >= 1.0.103
Requires:       crate(serde-1/serde-derive) >= 1.0.103
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust palette crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serializing
Summary:        Convert and manage colors with a focus on correctness, flexibility and ease of use - feature "serializing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Provides:       crate(%{pkgname}/serializing) = %{version}

%description -n %{name}+serializing
This metapackage enables feature "serializing" for the Rust palette crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        Convert and manage colors with a focus on correctness, flexibility and ease of use - feature "std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(approx-0.5/std) >= 0.5.0
Requires:       crate(palette-math-0.7/std) >= 0.7.7
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust palette crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+wide
Summary:        Convert and manage colors with a focus on correctness, flexibility and ease of use - feature "wide"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(palette-math-0.7/wide) >= 0.7.7
Requires:       crate(wide-0.7) >= 0.7.3
Provides:       crate(%{pkgname}/wide) = %{version}

%description -n %{name}+wide
This metapackage enables feature "wide" for the Rust palette crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
