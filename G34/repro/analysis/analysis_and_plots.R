# 0. 若尚未安裝套件，請先在 Console 執行一次（裝好後可保持註解）：
# install.packages(c("readxl", "dplyr", "tidyr", "ggplot2"))

suppressPackageStartupMessages({
  library(readxl)
  library(dplyr)
  library(tidyr)
  library(ggplot2)
})

# ------------------------------------------------------------
# 1. 讀取資料（兩份皆直接指定路徑讀取）
# ------------------------------------------------------------
df <- as.data.frame(read_excel("data/combo_evaluation_all.xlsx"))

sum_df <- as.data.frame(read_excel("data/summary_by_route_role.xlsx"))

cat("主資料筆數與欄位數:", nrow(df), "列 x", ncol(df), "欄\n")
cat("彙總表筆數與欄位數:", nrow(sum_df), "列 x", ncol(sum_df), "欄\n")
cat("營養全達標總數:", sum(as.logical(df$營養全達標)), "/", nrow(df),
    sprintf("(%.2f%%)\n", mean(as.logical(df$營養全達標)) * 100))

# ------------------------------------------------------------
# 2. 獨立重算核對：彙總表 vs. 主資料逐組彙總
# ------------------------------------------------------------
recalc_sum <- df %>%
  group_by(方案類型, 通路組合, 族群角色) %>%
  summarise(
    重算_總組合數 = n(),
    重算_全達標數 = sum(as.logical(營養全達標), na.rm = TRUE),
    重算_熱量超標數 = sum(!as.logical(熱量達標), na.rm = TRUE),
    重算_蛋白質不足數 = sum(!as.logical(蛋白質達標), na.rm = TRUE),
    重算_碳水超標數 = sum(!as.logical(碳水達標), na.rm = TRUE),
    重算_脂肪超標數 = sum(!as.logical(脂肪達標), na.rm = TRUE),
    .groups = "drop"
  )

check_join <- sum_df %>%
  left_join(recalc_sum, by = c("方案類型", "通路組合", "族群角色")) %>%
  mutate(
    完全相符 = (總組合數 == 重算_總組合數) &
      (全達標數 == 重算_全達標數) &
      (熱量超標數 == 重算_熱量超標數) &
      (蛋白質不足數 == 重算_蛋白質不足數) &
      (碳水超標數 == 重算_碳水超標數) &
      (脂肪超標數 == 重算_脂肪超標數)
  )

cat("彙總表 16 列與主資料重算完全相符:", all(check_join$完全相符), "\n")

# ------------------------------------------------------------
# 3. 同通路基準 vs. 跨通路混搭：Fisher 精確檢定
# ------------------------------------------------------------
cat("\n--- 同通路基準 vs. 跨通路混搭（營養全達標） ---\n")
tab_plan <- table(df$方案類型, as.logical(df$營養全達標))
print(tab_plan)
fisher_plan <- fisher.test(tab_plan)
print(fisher_plan)

# ------------------------------------------------------------
# 4. 各項指標 95% 信賴區間（Wilson / prop.test 無連續性校正）與 Fisher 檢定
# ------------------------------------------------------------
metrics <- c("熱量達標", "蛋白質達標", "碳水達標", "脂肪達標",
             "營養全達標", "預算100內全達標", "預算120內全達標", "預算150內全達標")

metric_summary <- lapply(metrics, function(m) {
  sub_df <- df %>%
    group_by(方案類型) %>%
    summarise(
      指標 = m,
      達標數 = sum(as.logical(.data[[m]]), na.rm = TRUE),
      總數 = n(),
      達標率 = 達標數 / 總數,
      ci_low = prop.test(達標數, 總數, correct = FALSE)$conf.int[1],
      ci_high = prop.test(達標數, 總數, correct = FALSE)$conf.int[2],
      .groups = "drop"
    )
  tb <- table(df$方案類型, as.logical(df[[m]]))
  p_val <- tryCatch(fisher.test(tb)$p.value, error = function(e) NA_real_)
  sub_df$fisher_p <- p_val
  sub_df
}) %>% bind_rows()

cat("\n--- 各項指標 95% 信賴區間與 Fisher 檢定 ---\n")
print(metric_summary)

# ------------------------------------------------------------
# 5. 四大通路組合 95% 信賴區間
# ------------------------------------------------------------
combo_summary <- df %>%
  group_by(通路組合) %>%
  summarise(
    達標數 = sum(as.logical(營養全達標), na.rm = TRUE),
    總數 = n(),
    達標率 = 達標數 / 總數,
    ci_low = prop.test(達標數, 總數, correct = FALSE)$conf.int[1],
    ci_high = prop.test(達標數, 總數, correct = FALSE)$conf.int[2],
    .groups = "drop"
  )

cat("\n--- 四大通路組合營養全達標率與 95% 信賴區間 ---\n")
print(combo_summary)

# ------------------------------------------------------------
# 6. ggplot2 繪圖與存檔
# ------------------------------------------------------------
p1 <- ggplot(combo_summary, aes(x = reorder(通路組合, -達標率), y = 達標率 * 100, fill = 通路組合)) +
  geom_col(width = 0.55, show.legend = FALSE) +
  geom_errorbar(aes(ymin = ci_low * 100, ymax = ci_high * 100), width = 0.15, linewidth = 0.8) +
  geom_text(aes(y = ci_high * 100 + 0.6,
                label = sprintf("%.2f%%\n(%d/%d)", 達標率 * 100, 達標數, 總數)),
            vjust = 0, size = 3.5) +
  ylim(0, max(combo_summary$ci_high * 100) + 3) +
  labs(
    title = "各通路組合「營養全達標率」與 95% 信賴區間",
    x = "通路組合",
    y = "全達標率 (%)"
  ) +
  theme_minimal(base_size = 12) +
  theme(axis.text.x = element_text(angle = 15, hjust = 1))

print(p1)
ggsave("results/plot1_combo_compliance_ci.png", plot = p1, width = 8, height = 5, dpi = 300)

p2 <- ggplot(sum_df, aes(x = 族群角色, y = 通路組合, fill = 全達標率_百分比)) +
  geom_tile(color = "white", linewidth = 0.8) +
  geom_text(aes(label = sprintf("%.1f%%\n(%d/%d)", 全達標率_百分比, 全達標數, 總組合數)),
            size = 3.2) +
  scale_fill_gradient(low = "#F7FBFF", high = "#2B8CBE", name = "全達標率 (%)") +
  labs(
    title = "各通路組合 × 族群角色「營養全達標率」",
    x = "族群角色",
    y = "通路組合"
  ) +
  theme_minimal(base_size = 11) +
  theme(axis.text.x = element_text(angle = 15, hjust = 1))

print(p2)
ggsave("results/plot2_route_role_heatmap.png", plot = p2, width = 8.5, height = 5, dpi = 300)

# ------------------------------------------------------------
# 7. 測試案例核對（正常配餐 + 資料集極端邊界 + 異常合成數值）
# ------------------------------------------------------------
cat("\n--- 測試案例 1：正常全達標配餐 ---\n")
print(head(df[as.logical(df$營養全達標),
              c("組合名稱", "族群角色", "總價格", "總熱量", "總蛋白質", "總澱粉", "總脂肪", "未達標原因")], 3))

cat("\n--- 測試案例 2：極端邊界值（最低/最高熱量與價格） ---\n")
print(df[c(which.min(df$總熱量), which.max(df$總熱量), which.min(df$總價格), which.max(df$總價格)),
         c("組合名稱", "族群角色", "總價格", "總熱量", "總蛋白質", "總澱粉", "總脂肪", "未達標原因")])

cat("\n--- 測試案例 3：合成極端/異常數值防呆檢查 ---\n")
extreme_case <- data.frame(
  組合名稱 = "極端異常測試餐",
  總價格 = c(9999, -50, 0),
  總熱量 = c(9999, -100, 0),
  總蛋白質 = c(0, -10, 500),
  總澱粉 = c(999, -20, 0),
  總脂肪 = c(999, -10, 0),
  stringsAsFactors = FALSE
)
extreme_case$有無負值或爆表 <- with(extreme_case,
                             總價格 < 0 | 總熱量 < 0 | 總蛋白質 < 0 | 總澱粉 < 0 | 總脂肪 < 0 |
                               總熱量 > 3000 | 總價格 > 2000 |
                               總價格 == 0 | 總熱量 == 0 | 總蛋白質 > 200
)
print(extreme_case)
