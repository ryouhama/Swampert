# Create Pull Request

PRを作成します。

## 手順

1. 以下のコマンドを並列で実行して、現在の状態を確認:
   - `git status` で未追跡ファイルと変更を確認（-uallフラグは使用しない）
   - `git diff` でステージされた/されていない変更を確認
   - `git log --oneline -10` で最近のコミット履歴を確認
   - `git branch -vv` で現在のブランチとリモート追跡状態を確認

2. ベースブランチ（通常は`prod`または`main`）からの全ての変更を分析:
   - `git log [base-branch]..HEAD --oneline` でコミット一覧を取得
   - `git diff [base-branch]...HEAD` で全体の差分を確認

3. 変更内容を分析し、PRの内容を作成:
   - 変更の性質を要約（新機能、バグ修正、リファクタリングなど）
   - 簡潔で分かりやすいタイトルを作成
   - 変更点を箇条書きでまとめる

4. 必要に応じてリモートにプッシュ:
   - 未プッシュのコミットがあれば `git push -u origin [branch-name]`

5. `gh pr create`コマンドでPRを作成:
   ```
   gh pr create --title "PRタイトル" --body "$(cat <<'EOF'
   ## Summary
   - 変更点1
   - 変更点2

   ## Test plan
   - [ ] テスト項目1
   - [ ] テスト項目2

   🤖 Generated with [Claude Code](https://claude.com/claude-code)
   EOF
   )"
   ```

6. 作成されたPRのURLを表示

## 注意事項
- コミットされていない変更がある場合は、先にコミットするか確認を求める
- .envファイルなどの機密情報が含まれていないか確認する
- PRタイトルは日本語または英語で、変更内容を端的に表現する
