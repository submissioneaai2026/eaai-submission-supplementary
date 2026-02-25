import torch
import torch.nn as nn
import torch.nn.functional as F
import pytorch_lightning as pl


class UwbSimple(pl.LightningModule):
    def __init__(self):
        super().__init__()
        self.save_hyperparameters()

        self.conv_layers = nn.Sequential(
            nn.Conv1d(2, 8, kernel_size=9),
            nn.ReLU(),
            nn.Conv1d(8, 16, kernel_size=9),
            nn.ReLU(),
            nn.Conv1d(16, 32, kernel_size=7),
            nn.ReLU(),
            nn.Conv1d(32, 64, kernel_size=7),
            nn.ReLU(),
            nn.Conv1d(64, 128, kernel_size=5),
            nn.ReLU(),
            nn.Conv1d(128, 256, kernel_size=5),
            nn.ReLU()
        )

        self.flatten_dim = self._get_flatten_dim()
        self.fc_layers = nn.Sequential(
            nn.Linear(self.flatten_dim, 64),
            nn.ReLU(),
            nn.Dropout(0.35),
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Dropout(0.35),
            nn.Linear(32, 1)
        )

    def _get_flatten_dim(self):
        dummy_input = torch.zeros((1, 2, 64))
        x = self.conv_layers(dummy_input)
        return x.view(1, -1).shape[1]

    def forward(self, x):
        x = x.permute(0, 2, 1)
        x = self.conv_layers(x)
        x = x.flatten(start_dim=1)
        x = self.fc_layers(x)
        return x.squeeze(-1)

    def training_step(self, batch, batch_idx):
        x, y, _ = batch
        y_hat = self.forward(x)
        loss = F.mse_loss(y_hat, y)
        self.log("train_loss", loss, on_step=True, on_epoch=True, prog_bar=True, sync_dist=True)
        return loss

    def validation_step(self, batch, batch_idx):
        x, y, _ = batch
        y_hat = self.forward(x)
        loss = F.l1_loss(y_hat, y)
        self.log("val_loss", loss, on_step=False, on_epoch=True, prog_bar=True, sync_dist=True)

    def test_step(self, batch, batch_idx):
        x, y, _ = batch
        y_hat = self.forward(x)
        loss = F.l1_loss(y_hat, y)
        self.log("test_loss", loss, on_step=False, on_epoch=True, prog_bar=True, sync_dist=True)

    def configure_optimizers(self):
        return torch.optim.Adam(
            self.parameters(), 
            lr=0.0001, 
            weight_decay=0.0005
        )
