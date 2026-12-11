/// Plain data classes shared by every data backend (Firebase or local stand-in).
library;

class AppUser {
  const AppUser({required this.uid, this.displayName, this.email});

  final String uid;
  final String? displayName;
  final String? email;
}

/// `farms/{farmId}` (docs/v1-prototype-design.md section 1.3).
/// Only the fields phase 0 uses; later phases add fields without migration
/// because Firestore documents tolerate missing fields.
class Farm {
  const Farm({
    required this.id,
    required this.name,
    required this.memberUids,
    this.cautionAckAt,
    this.createdAt,
  });

  final String id;
  final String name;
  final List<String> memberUids;

  /// Time the user pressed "รับทราบ" on S0x. null = S0x not yet acknowledged.
  final DateTime? cautionAckAt;
  final DateTime? createdAt;

  Farm copyWith({String? name, DateTime? cautionAckAt}) => Farm(
    id: id,
    name: name ?? this.name,
    memberUids: memberUids,
    cautionAckAt: cautionAckAt ?? this.cautionAckAt,
    createdAt: createdAt,
  );
}
