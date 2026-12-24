makeLesson("S311", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Gần",
        100
      ],
      [
        "set",
        "Xa",
        160
      ],
      [
        "go",
        -40,
        -30
      ],
      [
        "say",
        "Chọn lá"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "either",
        [
          "<",
          [
            "var",
            "Gần"
          ],
          [
            "var",
            "Xa"
          ]
        ],
        [
          [
            "go",
            -40,
            70
          ],
          [
            "say",
            "Tới gần"
          ]
        ],
        [
          [
            "dir",
            0
          ],
          [
            "say",
            "Chỉ lá gần"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "flag"
      ]
    ],
    [
      2,
      [
        "flag"
      ]
    ]
  ],
  "vars": [
    "Gần",
    "Xa"
  ],
  "lists": {},
  "hiddenVars": [
    "Gần",
    "Xa"
  ],
  "bugs": [
    {
      "path": [
        1,
        2,
        1
      ],
      "kind": "condition",
      "wrong": [
        ">",
        [
          "var",
          "Gần"
        ],
        [
          "var",
          "Xa"
        ]
      ]
    }
  ],
  "count": 1,
  "tests": {
    "x": -40,
    "y": 70,
    "startX": -40,
    "Gần": 100,
    "Xa": 160,
    "dir": 90,
    "say": "Tới gần"
  },
  "hint": "Đảo dấu:Đổi nhỏ hơn thành lớn hơn.",
  "positions": [
    [
      -40,
      -30
    ],
    [
      120,
      -30
    ],
    [
      -40,
      70
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    80
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Ếch. Ếch so khoảng tới lá với khoảng tới cá rồi nhảy tới chỗ gần hơn. Nếu so ngược, ếch chỉ lên lá gần và không nhảy.",
    "call": "Ếch chỉ lá gần hơn nếu chọn sai",
    "alt": 4
  }
});
