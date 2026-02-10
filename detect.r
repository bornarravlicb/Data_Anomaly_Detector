args <- commandArgs(trailingOnly=TRUE)
library(isotree)
library(dplyr)
library(tidyr)

data <- read.csv(args[1])
numeric_data <- data %>% select(where(is.numeric))

if(ncol(numeric_data)==0){
    write.csv(data.frame(), args[2], row.names=FALSE)
    quit()
}

model <- isolation.forest(numeric_data, ntrees=100, sample_size=min(256,nrow(numeric_data)))
scores <- predict(model, numeric_data)
threshold <- quantile(scores, 0.95)
anomaly_idx <- which(scores >= threshold)

anomalies <- numeric_data[anomaly_idx, , drop=FALSE] %>%
    mutate(row_id = anomaly_idx, score = scores[anomaly_idx]) %>%
    pivot_longer(cols = -c(row_id, score), names_to = "column_name", values_to = "value")

write.csv(anomalies, args[2], row.names=FALSE)
