import SwiftUI

/// Temporary baseline screen. The real app shell (home, navigation) is defined
/// by an approved feature spec and replaces this view.
struct RootView: View {
    var body: some View {
        VStack(spacing: 12) {
            Text("TOEIC Master")
                .font(.largeTitle.bold())
                .accessibilityAddTraits(.isHeader)
            Text("Project baseline")
                .font(.body)
                .foregroundStyle(.secondary)
        }
        .padding()
    }
}

#Preview {
    RootView()
}
